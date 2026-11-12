from rest_framework import viewsets, permissions
from .models import Movie, StreamingChannel
from .serializers import MovieSerializer, StreamingChannelSerializer
from .permissions import IsOwnerOrReadOnly, IsAdminOrReadOnly


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class StreamingChannelViewSet(viewsets.ModelViewSet):
    queryset = StreamingChannel.objects.all()
    serializer_class = StreamingChannelSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrReadOnly]
