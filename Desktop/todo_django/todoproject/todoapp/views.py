from django.shortcuts import get_object_or_404, redirect, render
from .forms import indexs
from .models import Index

# Create your views here.
def index(request):
    edit=None
    edit_id=request.GET.get('edit')
    if edit_id:
        edit=get_object_or_404(Index,id=edit_id)
    if request.method=='POST':
        if edit:
            form=indexs(request.POST,instance=edit)
        else:

            form=indexs(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        if edit:
            form=indexs(instance=edit)
        else:
            form=indexs()
    test=Index.objects.all()
    return render(request,'index.html',{'form':form,'test':test})
def delete(request,pk):
    text=get_object_or_404(Index,pk=pk)
    text.delete()
    return redirect('index')
def complete(request,pk):
    task=get_object_or_404(Index,pk=pk)
    task.completed=not task.completed
    task.save()
    return redirect('index')