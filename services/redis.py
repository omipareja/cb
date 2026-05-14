from core.config import settings
import time
import redis


class RedisClient:
    """ Redis client. """
    def __init__(self):
        self.client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            decode_responses=True
        )
    
    def get_state(self) -> str:
        """ Get the current state of the system. """
        return self.client.get("cb:state") or "closed"
    
    def set_state(self, new_state: str) -> None:
        """ Set the current state of the system. """
        self.client.set("cb:state", new_state)
        if new_state == "open":
            self.client.set("cb:opened_at", time.time())
            
    def get_failure_count(self) -> int:
        """ Get the current failure count. """
        value = self.client.get("cb:failures")
        return int(value) if value else 0
    
    def increment_failure(self) -> int:
        """ Increment the failure count. """
        count = self.client.incr("cb:failures")
        if count == 1:
            self.client.expire("cb:failures", settings.FAILURE_WINDOW)
        return count
    
    def get_opened_at(self) -> float:
        """ Get the timestamp when the circuit was opened. """
        value = self.client.get("cb:opened_at")
        return float(value) if value else 0.0
    
    def reset_failures(self) -> None:
        """ Reset the failure count. """
        self.client.delete("cb:failures", "cb:opened_at")

