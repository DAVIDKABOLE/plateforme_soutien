from django.shortcuts import render,redirect
from .models import Document


def upload_document(request):
    if request.method=='POST':
        titre =request.POST["titre"]
        fichiers=request.FILES["fichiers"]
        Document.objects.create(
            titre=titre,
            fichier=fichiers,
            utilisateur=request.user

        )
        return redirect('/')
    return render(request,"upload.html")
def home(request):
    document=Document.objects.all()
    return render(request, 'home.html',{"document":document})