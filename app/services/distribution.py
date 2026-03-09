from app.plugins.twitter import TwitterPlugin
from app.plugins.meta import MetaPlugin
from app.plugins.tiktok import TikTokPlugin
from app.plugins.youtube import YouTubePlugin
from app.models.content import GeneratedContent
import asyncio
from typing import List

class DistributionService:
    def __init__(self):
        self.plugins = [
            TwitterPlugin(),
            MetaPlugin(),
            TikTokPlugin(),
            YouTubePlugin()
        ]

    async def distribute_to_all(self, content: GeneratedContent) -> List[dict]:
        tasks = [plugin.post(content) for plugin in self.plugins]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Handle potential exceptions in individual plugins
        processed_results = []
        for res in results:
            if isinstance(res, Exception):
                processed_results.append({"status": "error", "message": str(res)})
            else:
                processed_results.append(res)
                
        return processed_results
