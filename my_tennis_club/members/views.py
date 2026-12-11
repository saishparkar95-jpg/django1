from django.shortcuts import render
from django.http import HttpResponse

def members(request):
    return HttpResponse("Hello World!")




# from django.http import HttpResponse
# from django.template import loader

# #def members(reuqest):
#     template=loader.get_template('myfirst.html')
#     return HttpResponse(template.render())