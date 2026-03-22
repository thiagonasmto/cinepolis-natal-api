from config.settings import redis_client

LOCK_TIMEOUT = 600

class SeatLockService:

    @staticmethod
    def lock_seat(session_id: int, seat_id: int, user_id: int) -> bool:
        key = f"seat_lock:{session_id}:{seat_id}"

        result = redis_client.set(
            key,
            user_id,
            nx=True,
            ex=LOCK_TIMEOUT
        )

        return result is True

    @staticmethod
    def unlock_seat(session_id: int, seat_id: int):
        key = f"seat_lock:{session_id}:{seat_id}"
        redis_client.delete(key)

    @staticmethod
    def is_locked(session_id: int, seat_id: int) -> bool:
        key = f"seat_lock:{session_id}:{seat_id}"
        return redis_client.exists(key) == 1
    
    @staticmethod
    def get_lock_owner(session_id: int, seat_id: int):
        key = f"seat_lock:{session_id}:{seat_id}"
        return redis_client.get(key)