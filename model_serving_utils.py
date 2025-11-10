from mlflow.deployments import get_deploy_client
from databricks.sdk import WorkspaceClient

def _convert_to_dict(obj):
    """Recursively convert objects to dictionaries."""
    if isinstance(obj, dict):
        return {k: _convert_to_dict(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [_convert_to_dict(item) for item in obj]
    else:
        # For non-dict, non-list objects, try to convert them
        try:
            if hasattr(obj, 'as_dict') and callable(getattr(obj, 'as_dict', None)):
                return _convert_to_dict(obj.as_dict())
            elif hasattr(obj, '__dict__'):
                return _convert_to_dict(vars(obj))
            else:
                return obj
        except AttributeError as e:
            print(f"Warning: Could not convert object of type {type(obj)}: {e}")
            return str(obj)

def _get_endpoint_task_type(endpoint_name: str) -> str:
    """Get the task type of a serving endpoint."""
    w = WorkspaceClient()
    ep = w.serving_endpoints.get(endpoint_name)
    return ep.task

def is_endpoint_supported(endpoint_name: str) -> bool:
    """Check if the endpoint has a supported task type."""
    task_type = _get_endpoint_task_type(endpoint_name)
    supported_task_types = [
        "agent/v1/chat", 
        "agent/v2/chat", 
        "agent/v1/responses",
        "agent/v2/responses",
        "llm/v1/chat"
    ]
    return task_type in supported_task_types

def _validate_endpoint_task_type(endpoint_name: str) -> None:
    """Validate that the endpoint has a supported task type."""
    if not is_endpoint_supported(endpoint_name):
        raise Exception(
            f"Detected unsupported endpoint type for this basic chatbot template. "
            f"This chatbot template only supports chat completions-compatible endpoints. "
            f"For a richer chatbot template with support for all conversational endpoints on Databricks, "
            f"see https://docs.databricks.com/aws/en/generative-ai/agent-framework/chat-app"
        )

def _query_endpoint(endpoint_name: str, messages: list[dict[str, str]], max_tokens) -> list[dict[str, str]]:
    """Calls a model serving endpoint."""
    _validate_endpoint_task_type(endpoint_name)
    
    task_type = _get_endpoint_task_type(endpoint_name)
    
    # Handle agent/v1/responses and agent/v2/responses differently
    if task_type in ["agent/v1/responses", "agent/v2/responses"]:
        # Use the predict method for agent endpoints with the correct schema
        res = get_deploy_client('databricks').predict(
            endpoint=endpoint_name,
            inputs={
                'input': messages,  # Agent endpoints expect 'input' not 'messages'
                'max_output_tokens': max_tokens  # Agent endpoints expect 'max_output_tokens'
            },
        )
        
        # Convert response to dict, handling nested objects
        res_dict = _convert_to_dict(res)
        
        # Extract the response from agent v2 format (output field)
        if "output" in res_dict and res_dict["output"]:
            output_items = res_dict["output"]
            if isinstance(output_items, list) and len(output_items) > 0:
                # Get the first output item (usually the message)
                output_item = output_items[0]
                if isinstance(output_item, dict):
                    # Extract content from the output item
                    content_items = output_item.get("content", [])
                    if isinstance(content_items, list):
                        # Combine all text content
                        text_parts = []
                        for content in content_items:
                            if isinstance(content, dict):
                                text = content.get("text", "")
                                if text:
                                    text_parts.append(text)
                        
                        if text_parts:
                            combined_text = "\n\n".join(text_parts)
                            return [{
                                "role": output_item.get("role", "assistant"),
                                "content": combined_text
                            }]
        
        # Try choices[0].message.content (OpenAI-style response)
        if "choices" in res_dict and res_dict["choices"]:
            choice = res_dict["choices"][0]
            if "message" in choice:
                message = choice["message"]
                return [{
                    "role": message.get("role", "assistant"),
                    "content": message.get("content", str(message))
                }]
        
        # Try predictions (Databricks agent response style)
        if "predictions" in res_dict and res_dict["predictions"]:
            prediction = res_dict["predictions"][0]
            if isinstance(prediction, dict):
                content = prediction.get("content") or prediction.get("text") or prediction.get("response")
                if content:
                    return [{"role": "assistant", "content": content}]
        
        # Try direct content/text fields
        if "content" in res_dict:
            return [{"role": "assistant", "content": res_dict["content"]}]
        elif "text" in res_dict:
            return [{"role": "assistant", "content": res_dict["text"]}]
        elif "response" in res_dict:
            return [{"role": "assistant", "content": res_dict["response"]}]
        
        # Last resort: return string representation
        return [{"role": "assistant", "content": str(res_dict)}]
    
    # Use the predict method for chat endpoints
    res = get_deploy_client('databricks').predict(
        endpoint=endpoint_name,
        inputs={'messages': messages, "max_tokens": max_tokens},
    )
    if "messages" in res:
        return res["messages"]
    elif "choices" in res:
        choice_message = res["choices"][0]["message"]
        choice_content = choice_message.get("content")
        
        # Case 1: The content is a list of structured objects
        if isinstance(choice_content, list):
            combined_content = "".join([part.get("text", "") for part in choice_content if part.get("type") == "text"])
            reformatted_message = {
                "role": choice_message.get("role"),
                "content": combined_content
            }
            return [reformatted_message]
        
        # Case 2: The content is a simple string
        elif isinstance(choice_content, str):
            return [choice_message]
    raise Exception("This app can only run against:"
                    "1) Databricks foundation model or external model endpoints with the chat task type (described in https://docs.databricks.com/aws/en/machine-learning/model-serving/score-foundation-models#chat-completion-model-query)"
                    "2) Databricks agent serving endpoints that implement the conversational agent schema documented "
                    "in https://docs.databricks.com/aws/en/generative-ai/agent-framework/author-agent")

def query_endpoint(endpoint_name, messages, max_tokens):
    return _query_endpoint(endpoint_name, messages, max_tokens)[-1]
