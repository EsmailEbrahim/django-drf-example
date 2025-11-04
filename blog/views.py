from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer


class PostViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for viewing and editing Post instances.
    Provides list(), create(), retrieve(), update(), partial_update(), destroy()
    """
    queryset = Post.objects.all().select_related('author').prefetch_related('comments')
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    # Enable filtering and search
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['author__username', 'published']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'title']

    # Example: Custom endpoint — /posts/{id}/publish/
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def publish(self, request, pk=None):
        post = self.get_object()
        if post.published:
            return Response({'status': 'already published'}, status=status.HTTP_400_BAD_REQUEST)
        post.published = True
        post.save()
        return Response({'status': 'post published'})

    # Example: Custom list endpoint — /posts/recent/
    @action(detail=False, methods=['get'])
    def recent(self, request):
        recent_posts = Post.objects.order_by('-created_at')[:5]
        serializer = self.get_serializer(recent_posts, many=True)
        return Response(serializer.data)


class CommentViewSet(viewsets.ModelViewSet):
    """
    Handles CRUD for comments.
    """
    queryset = Comment.objects.all().select_related('post', 'user')
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Automatically assign current user to the comment
        serializer.save(user=self.request.user)
