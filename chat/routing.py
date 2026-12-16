from django.urls import re_path
from . import consumers as cs

websocket_urlpatterns = [
    re_path(r'ws/chat/room/(?P<course_id>\d+)/$', cs.ChatConsumer.as_asgi())
]
