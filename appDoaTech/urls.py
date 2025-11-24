from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.shortcuts import render
from .views import (
    InstituicaoListView, InstituicaoCreateView, InstituicaoUpdateView, InstituicaoDeleteView,
    DoadorListView, DoadorCreateView, DoadorUpdateView, DoadorDeleteView,
    DoacaoListView, DoacaoCreateView, DoacaoUpdateView, DoacaoDeleteView, qr_scan_view, cadastro_view
)

urlpatterns = [
    # Instituição
    path('instituicoes/', InstituicaoListView.as_view(), name='instituicao_list'),
    path('instituicoes/novo/', InstituicaoCreateView.as_view(), name='instituicao_create'),
    path('instituicoes/<int:pk>/editar/', InstituicaoUpdateView.as_view(), name='instituicao_update'),
    path('instituicoes/<int:pk>/excluir/', InstituicaoDeleteView.as_view(), name='instituicao_delete'),

    # Doador
    path('doadores/', DoadorListView.as_view(), name='doador_list'),
    path('doadores/novo/', DoadorCreateView.as_view(), name='doador_create'),
    path('doadores/<int:pk>/editar/', DoadorUpdateView.as_view(), name='doador_update'),
    path('doadores/<int:pk>/excluir/', DoadorDeleteView.as_view(), name='doador_delete'),

    # Doação
    path('doacoes/', DoacaoListView.as_view(), name='doacoes_list'),
    path('doacoes/novo/', DoacaoCreateView.as_view(), name='doacoes_create'),
    path('doacoes/<int:pk>/editar/', DoacaoUpdateView.as_view(), name='doacoes_update'),
    path('doacoes/<int:pk>/excluir/', DoacaoDeleteView.as_view(), name='doacoes_delete'),
    path("qr-scan/", qr_scan_view, name="qr_scan"),
    path("doacoes/", DoacaoListView.as_view(), name="doacoes_list"),

    #Login
    path("", lambda request: render(request, "inicio.html"), name="inicio"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("cadastro/", cadastro_view, name="cadastro"),
    path("qr-scan/", qr_scan_view, name="qr_scan"),
    path("escolher-instituicao/", views.escolher_instituicao_view, name="escolher_instituicao"),

    path('', views.identificacao_view, name='identificacao'),
    path('escolher-instituicao/', views.escolher_instituicao_view, name='escolher_instituicao'),
    path('qr-scan/', views.qr_scan_view, name='qr_scan'),
    path("agradecimento/", views.agradecimento_view, name="agradecimento"),
] 