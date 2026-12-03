from django.shortcuts import render, redirect

from .models import SintomaOpcao
from .models import MensagemTriagem


def assistente_triagem(request):
    if request.method == 'POST':
        sintoma_id = request.POST.get('sintoma_id')
        texto_usuario = request.POST.get('mensagem', '').strip()

        if sintoma_id:
            sintoma = SintomaOpcao.objects.get(id=sintoma_id)
            texto_paciente = sintoma.nome
            texto_resposta = sintoma.orientacao
            especialidade = sintoma.especialidade_sugerida

        elif texto_usuario:
            texto_paciente = texto_usuario
            sintoma = SintomaOpcao.objects.filter(nome__icontains=texto_usuario).first()
            if sintoma:
                texto_resposta = sintoma.orientacao
                especialidade = sintoma.especialidade_sugerida
            else:
                texto_resposta = 'Entendi! Recomendamos agendar com um Clínico Geral para avaliar seus sintomas.'
                especialidade = 'Clínico Geral'

        if sintoma_id or texto_usuario:
            MensagemTriagem.objects.create(remetente='paciente', texto=texto_paciente)
            MensagemTriagem.objects.create(
                remetente='assistente',
                texto=texto_resposta,
                especialidade_indicada=especialidade,
            )
        return redirect('assistente_triagem')

    sintomas = SintomaOpcao.objects.all()
    mensagens = MensagemTriagem.objects.order_by('criado_em')
    return render(request, 'triagem/assistente.html', {
        'sintomas': sintomas,
        'mensagens': mensagens,
    })


def limpar_conversa(request):
    MensagemTriagem.objects.all().delete()
    return redirect('assistente_triagem')


def inicio(request):
    return render(request, 'triagem/inicio.html')


def consultas(request):
    return render(request, 'triagem/consultas.html')


def perfil(request):
    return render(request, 'triagem/perfil.html')