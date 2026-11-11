from rest_framework import serializers

from .models import Movie


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ('id', 'title', 'subtitle', 'director', 'description', 'owner')
        read_only_fields = ('owner',)
