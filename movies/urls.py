from rest_framework.routers import SimpleRouter

from .views import MovieViewSet, StreamingChannelViewSet

router = SimpleRouter()
router.register('movies', MovieViewSet, basename='movies')
router.register('streaming-channels', StreamingChannelViewSet, basename='streaming-channels')

urlpatterns = router.urls
