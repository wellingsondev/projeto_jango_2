from django import forms
from .models import Pessoa

class PessoaForm(forms.ModelForm):
    class Meta:
        model = Pessoa
        fields = ['nome', 'idade', 'email', 'telefone']

#PARA COLOCAR CLASSE CSS NOS CAMPOS DO FORMULÁRIO, VOCÊ PODE USAR O WIDGETS NO SEU FORMULÁRIO. AQUI ESTÁ UM EXEMPLO DE COMO FAZER ISSO:

#from django import forms
#from .models import Pessoa
#
#class PessoaForm(forms.ModelForm):
# 
#    class Meta:
#      model = Pessoa
#        fields = ['nome', 'idade', 'email']
#        widgets = {
#            'nome': forms.TextInput(attrs={'class': 'meu-input'}),
#            'idade': forms.NumberInput(attrs={'class': 'meu-input'}),
#            'email': forms.EmailInput(attrs={'class': 'meu-input'}),
#            'telefone': forms.TextInput(attrs={'class': 'meu-input'}),
#        }