from rest_framework.throttling import UserRateThrottle

class CasebookThrottle(UserRateThrottle):
    scope = "casebook"
