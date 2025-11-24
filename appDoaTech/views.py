from datetime import date
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Instituicao, Doador, Doacao, Instituicao
from .form import InstituicaoForm, DoadorForm, DoacaoForm, CustomUserCreationForm
from django.shortcuts import render, redirect
from django.utils.timezone import now
from django.contrib.auth import login

# ================= Instituição =================
class InstituicaoListView(ListView):
    model = Instituicao
    template_name = 'instituicao_list.html'

class InstituicaoCreateView(CreateView):
    model = Instituicao
    form_class = InstituicaoForm
    template_name= 'instituicao_form.html'
    success_url = reverse_lazy('instituicao_list')

class InstituicaoUpdateView(UpdateView):
    model = Instituicao
    form_class = InstituicaoForm
    template_name = 'instituicao_form.html'
    success_url = reverse_lazy('instituicao_list')

class InstituicaoDeleteView(DeleteView):
    model = Instituicao
    template_name = 'instituicao_confirm_delete.html'
    success_url = reverse_lazy('instituicao_list')


# ================= Doador =================
class DoadorListView(ListView):
    model = Doador
    template_name = 'doador_list.html'
    

class DoadorCreateView(CreateView):
    model = Doador
    form_class = DoadorForm
    template_name = 'doador_form.html'
    success_url = reverse_lazy('doador_list')

class DoadorUpdateView(UpdateView):
    model = Doador
    form_class = DoadorForm
    template_name = 'doador_form.html'
    success_url = reverse_lazy('doador_list')

class DoadorDeleteView(DeleteView):
    model = Doador
    template_name = 'doador_confirm_delete.html       '
    success_url = reverse_lazy('doador_list')

# ================= Doação =================

class DoacaoListView(ListView):
    model = Doacao
    template_name = 'doacoes_list.html'
    

class DoacaoCreateView(CreateView):
    model = Doacao
    template_name = 'doacoes_form.html'
    form_class = DoacaoForm
    success_url = reverse_lazy('doacoes_list')

class DoacaoUpdateView(UpdateView):
    model = Doacao
    template_name = 'doacoes_form.html'
    form_class = DoacaoForm
    success_url = reverse_lazy('doacoes_list')

class DoacaoDeleteView(DeleteView):
    model = Doacao
    template_name = 'doacoes_confirm_delete.html'
    success_url = reverse_lazy('doacoes_list')

# ================= Qr =================

def qr_scan_view(request):
    if request.method == "POST":
        chave = request.POST.get("chave_cupom")

        if chave:
            # Pega a instituição escolhida (ou cria genérica)
            instituicao_id = request.session.get("instituicao_id")
            if instituicao_id:
                instituicao = Instituicao.objects.get(pk=instituicao_id)
            else:
                instituicao, created = Instituicao.objects.get_or_create(
                    nome="Instituição Genérica",
                    defaults={
                        "endereco": "Endereço padrão",
                        "chave_pix": "000000000000",
                        "telefone": "(00) 0000-0000"
                    }
                )

            # Verifica se o usuário está logado
            if request.user.is_authenticated:
                doador, _ = Doador.objects.get_or_create(
                    email=request.user.email,
                    defaults={
                        "nome": request.user.first_name or request.user.username,
                        "telefone": request.user.perfil.telefone if hasattr(request.user, "perfil") else "",
                    }
                )
                identifica = True
            else:
                doador, _ = Doador.objects.get_or_create(
                    email="anonimo@doatech.com",
                    defaults={"nome": "Anônimo", "telefone": ""}
                )
                identifica = False

            # Cria e salva a doação
            Doacao.objects.create(
                instituicao=instituicao,
                doador=doador,
                data= date.today(),
                chave_cupom=chave,
                identifica=identifica
            )

            return redirect("agradecimento")

    return render(request, "qr_scan.html")


# ================= Login =================
def cadastro_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("qr_scan")
    else:
        form = CustomUserCreationForm()
    return render(request, "cadastro.html", {"form": form})

# ================= Escolher instituição =================
def escolher_instituicao_view(request):
    if request.method == "POST":
        instituicao_id = request.POST.get("instituicao_id")
        request.session["instituicao_id"] = instituicao_id  # salva a escolha na sessão
        return redirect("qr_scan")
    
    instituicoes = Instituicao.objects.all()
    return render(request, "escolher_instituicao.html", {"instituicoes": instituicoes})

def identificacao_view(request):
    return render(request, "identificacao.html")

# ================= Agradecimento =================
def agradecimento_view(request):
    return render(request, "agradecimento.html")