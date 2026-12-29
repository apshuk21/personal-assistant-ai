def get_model(model_name: str, model_provider: str = "openai"):
    """Initialize and return a chat model based on the provider."""
    if model_provider == "openai":
        from langchain.chat_models import init_chat_model
        return init_chat_model(model_name)
    elif model_provider == "groq":
        from langchain.chat_models import init_chat_model
        return init_chat_model(model_name, model_provider="groq")
    else:
        raise ValueError(f"Unsupported model provider: {model_provider}")