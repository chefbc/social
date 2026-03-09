import google.generativeai as genai
from app.config import settings
from app.models.idea import Idea
from app.models.content import GeneratedContent
from sqlmodel import Session
import logging

logger = logging.getLogger(__name__)

class GenerationService:
    def __init__(self):
        if settings.gemini_api_key:
            genai.configure(api_key=settings.gemini_api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.model = None
            logger.warning("GEMINI_API_KEY not set. Generation will use placeholders.")

    async def generate_content(self, idea: Idea, session: Session) -> GeneratedContent:
        post_text = "Placeholder post text for: " + idea.title
        script = "Placeholder video script for: " + idea.title
        
        if self.model:
            try:
                # Generate post text
                post_prompt = f"Create a viral social media post caption for this idea: {idea.title}. Description: {idea.description}"
                post_response = self.model.generate_content(post_prompt)
                post_text = post_response.text

                # Generate video script
                script_prompt = f"Create a short 30-second video script for this idea: {idea.title}. Description: {idea.description}"
                script_response = self.model.generate_content(script_prompt)
                script = script_response.text
            except Exception as e:
                logger.error(f"Error calling Gemini: {e}")

        # Trigger Banana Nano (Placeholder)
        video_url = await self.trigger_banana_video(script)

        content = GeneratedContent(
            idea_id=idea.id,
            post_text=post_text,
            script=script,
            video_url=video_url
        )
        
        session.add(content)
        session.commit()
        session.refresh(content)
        return content

    async def trigger_banana_video(self, script: str) -> str:
        # Placeholder for Banana Nano API
        logger.info(f"Triggering Banana Nano for script: {script[:50]}...")
        return "https://example.com/generated_video.mp4"
