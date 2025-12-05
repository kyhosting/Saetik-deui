import asyncio
import logging
import os
import glob
from datetime import datetime, timedelta

logger = logging.getLogger("bot")


class BackgroundTasks:
    def __init__(self, client):
        self.client = client
        self.running = False

    async def start(self):
        self.running = True
        asyncio.create_task(self._expired_checker())
        asyncio.create_task(self._temp_cleanup())
        asyncio.create_task(self._session_cleanup())
        logger.info("Background tasks started")

    async def stop(self):
        self.running = False

    async def _expired_checker(self):
        from core.database import db
        
        while self.running:
            try:
                await db.reset_expired_users()
                logger.debug("Checked and reset expired users")
            except Exception as e:
                logger.error(f"Error in expired checker: {e}")
            
            await asyncio.sleep(3600)

    async def _temp_cleanup(self):
        while self.running:
            try:
                temp_files = glob.glob("tmp/*") + glob.glob("temp_*")
                now = datetime.now()
                
                for filepath in temp_files:
                    try:
                        mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                        if now - mtime > timedelta(hours=1):
                            os.remove(filepath)
                            logger.debug(f"Removed old temp file: {filepath}")
                    except Exception as e:
                        logger.error(f"Error removing temp file {filepath}: {e}")
                
            except Exception as e:
                logger.error(f"Error in temp cleanup: {e}")
            
            await asyncio.sleep(1800)

    async def _session_cleanup(self):
        from core.database import db
        
        while self.running:
            try:
                conn = await db.connect()
                cutoff = datetime.now() - timedelta(hours=24)
                await conn.execute(
                    "DELETE FROM user_sessions WHERE last_activity < ?",
                    (cutoff,)
                )
                await conn.commit()
                logger.debug("Cleaned up old sessions")
            except Exception as e:
                logger.error(f"Error in session cleanup: {e}")
            
            await asyncio.sleep(3600)
