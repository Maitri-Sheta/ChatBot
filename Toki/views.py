from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required

from .models import *
from .forms import *

@login_required
def chat_view(request):
    chat_group, _ = ChatGroup.objects.get_or_create(group_name='public_chat')
    chat_messages = chat_group.chat_message.all()[:30]
    form =ChatmessageCreateForm()

    if request.htmx:
        form=ChatmessageCreateForm(request.POST)
        if form.is_valid():
            message =form.save(commit=False)
            message.author =request.user
            message.group= chat_group
            message.save()
            context ={
                'message' : message,
                'user': request.user
            }
            return render(request, 'Toki/partials/chat_message_p.html', context)

    return render(request,'Toki/chat.html',{'chat_message' :chat_messages, 'form':form})