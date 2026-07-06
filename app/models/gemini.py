from app.config import get_settings
from app.models import BaseModel
from app.responses import Response
from google import genai
from google.genai import types

from app.messages import Message, MessageRole

class GeminiModel(BaseModel):
    def __init__(self):
        settings = get_settings()
        self.client = genai.Client(api_key=settings.gemini_api_key)
        self.model = settings.gemini_model
    
    def generate(self, messages: list[Message]) -> str:
        contents = self._get_user_content(messages=messages)
        system_instruction = self._get_system_instructions(messages=messages)
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
            config=type.GenerateContentConfig(
                system_instruction=system_instruction,
            )
        )
        
        return Response(
            content=response.text
        )
        
    
    def _get_system_instructions(
        self,
        messages: list[Message]
    ) -> str | None:
        system_messages = [
            message.content for message in messages if message.role == MessageRole.SYSTEM
        ]
        
        if not system_messages:
            return None
    
        return "\n".join(system_messages)
    
    def _get_user_content(
        self, 
        messages: list[Message]
    ) -> str | None:
        contents: list[types.Content] = []
        for message in messages:
            if message.role == MessageRole.SYSTEM:
                continue
                
            role = (
                "user" if message.role == MessageRole.USER else "model"
            )
            
            contents.append(
                role = role,
                parts = [
                    types.Part.from_text(
                        message.content
                    )
                ]
            )
            
        return contents