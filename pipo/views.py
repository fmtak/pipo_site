from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
from .models import Group, Reference, Concept, Processus, Mision, Activite, Contact
from django.template import loader




def index(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/index.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))


def acheter_biens_services(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/acheter_biens_services.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def amenager_locaux_techn(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/amenager_locaux_techn.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))


def ecoute_client(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/ecoute_client.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def effectuer_sav(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/effectuer_sav.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def etude_technique(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/etude_tech_maitrise_oeuvre.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def gerer_ressources_financieres(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/gerer_ressources_financieres.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def gerer_ressources_humaines(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/gerer_ressources_humaines.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def gerer_si(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/gerer_si.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def maitrise_RR(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/maitrise_RR.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def Mesurer_controler_satisfaction_client(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/Mesurer_controler_satisfaction_client.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def mise_en_place_detection_extinction_incendie(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/mise_en_place_detection_extinction_incendie.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def mise_en_place_du_reseau_secouru(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/mise_en_place_du_reseau_secouru.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def mise_en_place_infraphysique_datacenter(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/mise_en_place_infraphysique_datacenter.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def mise_en_place_reseau_elec_comm(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/mise_en_place_reseau_elec_comm.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def mise_en_place_securite_electronique(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/mise_en_place_securite_electronique.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def orientation_strategique(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/orientation_strategique.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def processus_management(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/processus_management.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def processus_realisation(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/processus_realisation.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))

def processus_support(request):

    data_list_index = Group.objects.exists
    template = loader.get_template('pipo/processus_support.html')
    context = {
        'data_list_index': data_list_index,
    }
    return HttpResponse(template.render(context, request))









#  Use view based on class that respect the DRY philosophy

from django.views.generic import View
# from pipo.models import Group, Reference
from . import data


class HomeConfView(View):

    def get(self, request):
        
        # template_name = 'main.html'

        context = {
            'data_header_list': data.data_header_list,
            'data_menu_list': data.data_menu_list,
            'data_main_list': data.data_main_list,
            'data_footer_list': data.data_footer_list,
            'data_process_management': data.data_process_management,
            'data_process_realisation': data.data_process_realisation,
            'data_process_support': data.data_process_support,
            'data_base_content_bloc': data.data_base_content_bloc,
            'data_base_nav': data.data_base_nav,
            }
    
        return render(request, 'pipo/main.html', context)







