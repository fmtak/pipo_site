

from django.urls import path
from . import views
from django.views.generic import TemplateView

from pipo.views import HomeConfView


app_name = 'pipo'

urlpatterns = [
    path('', views.index, name='index'),
    path('acheter_biens_services.html', views.acheter_biens_services, name='acheter_biens_services'),
    path('amenager_locaux_techn.html', views.amenager_locaux_techn, name='amenager_locaux_techn'),
    path('ecoute_client.html', views.ecoute_client, name='ecoute_client'),
    path('effectuer_sav.html', views.effectuer_sav, name='effectuer_sav'),
    path('etude_tech_maitriseoeuvre.html', views.etude_technique, name='etude_technique'),
    path('gerer_ressources_financieres.html', views.gerer_ressources_financieres, name='gerer_ressources_financieres'),
    path('gerer_ressources_humaines.html', views.gerer_ressources_humaines, name='gerer_ressources_humaines'),
    path('gerer_si.html', views.gerer_si, name='gerer_si'),
    path('maitrise_RR.html', views.maitrise_RR, name='maitrise_RR'),
    path('Mesurer_controler_satisfaction_client.html', views.Mesurer_controler_satisfaction_client, name='Mesurer_controler_satisfaction_client'),
    path('mise_en_place_detection_extinction_incendie.html', views.mise_en_place_detection_extinction_incendie, name='mise_en_place_detection_extinction_incendie'),
    path('mise_en_place_du_reseau_secouru.html', views.mise_en_place_du_reseau_secouru, name='mise_en_place_du_reseau_secouru'),
    path('mise_en_place_infraphysique_datacenter.html', views.mise_en_place_infraphysique_datacenter, name='mise_en_place_infraphysique_datacenter'),
    path('mise_en_place_reseau_elec_comm.html', views.mise_en_place_reseau_elec_comm, name='mise_en_place_reseau_elec_comm'),
    path('mise_en_place_securite_electronique.html', views.mise_en_place_securite_electronique, name='mise_en_place_securite_electronique'),
    path('orientation_strategique.html', views.orientation_strategique, name='orientation_strategique'),
    path('processus_management.html', views.processus_management, name='processus_management'),
    path('processus_realisation.html', views.processus_realisation, name='processus_realisation'),
    path('processus_support.html', views.processus_support, name='processus_support'),


    path('main.html', HomeConfView.as_view(), name='home_conf_view'),
]


