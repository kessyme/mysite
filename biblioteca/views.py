# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .models import Libro

@login_required
def aggiungilibro(request):
    if request.method == 'POST':
        Libro.objects.create(
            titolo = request.POST['titolo'],
            autore = request.POST['autore'],
            anno = request.POST['anno'],
            genere = request.POST['genere']
        )
        return redirect('lista')
    return render(request, 'biblioteca/aggiungi.html')

@login_required
def modificalibro(request, id):
    libro = Libro.objects.get(id = id)
    if request.method == 'POST':
        libro.titolo = request.POST['titolo']
        libro.autore = request.POST['autore']
        libro.anno = int(request.POST['anno'])
        libro.genere = request.POST['genere']
        libro.save()
        return redirect('lista')
    return render(request, 'biblioteca/modifica.html',
     {'libro': libro})


@login_required
def eliminalibro(request, id):
    Libro.objects.get(id=id).delete()
    return redirect('lista')



def home(request):
    return render(request, 'biblioteca/home.html')

    
@login_required
def lista_libri(request):
    libri = Libro.objects.all()   #SELECT * FROM biblioteca_libro
    # Passa la lista al template ( come return di funzione )
    return render(request, 'biblioteca/lista.html ', {'libri': libri 
})

def dettaglio_libro(request, id) :
    # id dalla URL , come parametro funzione
    libro = Libro.objects.get(id=id)
    return HttpResponse (
    f"<h1>{libro.titolo} </h1>"
    f"<p>Autore: {libro.autore}</p>"
 )

def catalogo(request):
    libri = Libro.objects.all()
    return render(request, 'biblioteca/catalogo.html', {
        'libri': libri,
        'totalelibri': libri.count()
    })