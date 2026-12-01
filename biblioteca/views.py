from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Livro, Author, Category
from .forms import LivroForm, AutorForm


class LivroListView(LoginRequiredMixin, ListView):
    model = Livro
    template_name = 'lista_livros.html'
    context_object_name = 'livros'
    ordering = ['titulo']


class LivroDetailView(LoginRequiredMixin, DetailView):
    model = Livro
    template_name = 'livro_detail.html'
    context_object_name = 'livro'


class LivroCreateView(LoginRequiredMixin, CreateView):
    model = Livro
    form_class = LivroForm
    template_name = 'livro_form.html'
    success_url = reverse_lazy('lista_livros')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Novo livro'
        context['botao'] = 'Cadastrar livro'
        return context

    def form_valid(self, form):
        form.instance.registered_by = self.request.user
        return super().form_valid(form)


class LivroUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Livro
    form_class = LivroForm
    template_name = 'livro_form.html'
    context_object_name = 'livro'
    success_url = reverse_lazy('lista_livros')

    def test_func(self):
        livro = get_object_or_404(Livro, pk=self.kwargs['pk'])
        return livro.registered_by == self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar livro'
        context['botao'] = 'Salvar alterações'
        return context


class LivroDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Livro
    template_name = 'livro_confirm_delete.html'
    success_url = reverse_lazy('lista_livros')

    def test_func(self):
        livro = get_object_or_404(Livro, pk=self.kwargs['pk'])
        return livro.registered_by == self.request.user


class SobreView(LoginRequiredMixin, TemplateView):
    template_name = 'sobre.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_livros'] = Livro.objects.count()
        context['livros_disponiveis'] = Livro.objects.filter(disponivel=True).count()
        return context


class AuthorDetailView(LoginRequiredMixin, DetailView):
    model = Author
    template_name = 'author_detail.html'
    context_object_name = 'author'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['livros'] = Livro.objects.filter(autor_many=self.object)
        return context


class AuthorCreateView(LoginRequiredMixin, CreateView):
    model = Author
    form_class = AutorForm
    template_name = 'author_form.html'
    success_url = reverse_lazy('lista_authors')


class AuthorListView(LoginRequiredMixin, ListView):
    model = Author
    template_name = 'lista_authors.html'
    context_object_name = 'authors'