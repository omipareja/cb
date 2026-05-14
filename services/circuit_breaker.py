import time
from  core.config import settings
from  services.redis import RedisClient

class CircuitBreakerOpenError(Exception):
    """ Exception raised when the circuit breaker is open. """
    pass


class CircuitBreaker:
    
    def __init__(self, redis_client: RedisClient):
        self.redis = redis_client
        self.failure_threshold = settings.FAILURE_THRESHOLD
        self.recovery_timeout = settings.RECOVERY_TIMEOUT
        
    def call(self, func):
        state = self.redis.get_state()
        if state == "open":
            time_elapsed = time.time() - self.redis.get_opened_at()
    
            if time_elapsed < self.recovery_timeout:
                print("Circuit breaker is open. Rejecting request.")
                raise CircuitBreakerOpenError("Circuit breaker is open, but recovery timeout has passed. Please try again.")
            
            print("Recovery timeout has passed. Moving to half-open state.")
            self.redis.set_state("half-open")
            state = "half-open"
        
        try:
            result = func()
            if state == "half-open":
                print("Circuit breaker is in half-open state. Setting to closed.")
                self.redis.set_state("closed")
                self.redis.reset_failures()
                
            return result
    
        except Exception as e:
            print("Incrementing failure count.")
            failueres = self.redis.increment_failure()
            
            if failueres >= self.failure_threshold:
                self.redis.set_state("open")
            raise e