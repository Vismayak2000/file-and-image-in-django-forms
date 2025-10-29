from django.shortcuts import get_object_or_404, redirect, render

from formapp.models import UploadFile
from .forms import UploadForm

def upload_view(request):
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('viewpage')
    else:
        form = UploadForm()
    return render(request, 'formimg.html', {'form': form})

def viewpage(request):
    uploads = UploadFile.objects.all()
    return render(request, 'view.html', {'uploads': uploads})

def edit_upload(request, pk):
    upload = get_object_or_404(UploadFile, pk=pk)
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES, instance=upload)
        if form.is_valid():
            form.save()
            return redirect('viewpage')
    else:
        form = UploadForm(instance=upload)
    return render(request, 'edit_upload.html', {'form': form, 'upload': upload})


def delete_upload(request, pk):
    upload = get_object_or_404(UploadFile, pk=pk)
    upload.delete()
    return redirect('viewpage')