from django.urls import path
from .views import (
    LivroListView, LivroDetailView, LivroCreateView, LivroUpdateView, LivroDeleteView,
    SobreView, AuthorDetailView, AuthorCreateView, AuthorListView
)

urlpatterns = [
    path('', LivroListView.as_view(), name='lista_livros'),
    path('livro/<int:pk>/', LivroDetailView.as_view(), name='livro_detail'),
    path('livro/novo/', LivroCreateView.as_view(), name='livro_form'),
    path('livro/<int:pk>/editar/', LivroUpdateView.as_view(), name='edit_livro'),
    path('livro/<int:pk>/excluir/', LivroDeleteView.as_view(), name='delete_livro'),
    path('sobre/', SobreView.as_view(), name='sobre'),
    
    path('author/<int:pk>/', AuthorDetailView.as_view(), name='author_detail'),
    path('author/novo/', AuthorCreateView.as_view(), name='author_form'),
    path('authors/', AuthorListView.as_view(), name='lista_authors'),
]