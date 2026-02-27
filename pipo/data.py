

from pipo.models import Group, Reference, Concept, Contact, Mision, Activite, Processus




data_header_list = {
    'position': 'head',
    'header': {
        'title': "PIPO ENGINEERING Sarl",
        'description_title': "Energie Durable",
        'description': "Ingenierie Energétique et des Télécommunications",
        'image-logo': "pipo/assets/Logo.png",
    },
    
}

data_menu_list = {
    'position': "menu",
    'menu': {
        "menu1": {
            'menu_item': 'ACCUEIL',
            'list_item': [],
        },
        "menu2": {
            'menu_item': 'PROJETS',
            'list_item': [],
        },
        "menu3": {
            'menu_item': 'ACTIVITES',
            'list_item': [],
        },
        "menu4": {
            'menu_item': 'LOGISTIQUES',
            'list_item': [],
        },
        "menu5": {
            'menu_item': 'FINANCES',
            'list_item': [],
        },
        "menu6": {
            'menu_item': 'PARTENAIRES',
            'list_item': [],
        },
    }, 
}










data_main_list = {
    'position': 'main',
    'main': {
        'menu_left': ['CLIENT', 'ENTREPRISE', 'BESOINS ET EXIGENCES'],
        'menu_right': ['CLIENT', 'ENTREPRISE', 'SATISFACTION'],
    },
}




data_base_nav = {
    
    'center-before': {
        'class': 'down-arrow',
        'img': {
            'path': ['pipo/assets/DownArrow.PNG'],
            'description': 'down-arrow',
            'class': 'DownArrow',
        },
        'side': {
            'id': 'cli-needs',
            'class': {
                'value_side': 'list-needs',
                'list-bloc': {
                    'class_list': 'need',
                    'list': ['CLIENT', 'ENTREPRISE', 'BESOINS ET EXIGENCES'],
                },
            },
        },
    },
    'center-after': {
        'class': 'left-arrow',
         'img': {
            'path': ['pipo/assets/RedArrowLeft.PNG'],
            'description': 'left-arrow',
            'class': 'LeftArrow',
        },
        'side': {
            'id': 'cli-satisfaction',
            'class': {
                'value_side': 'list-satisfaction',
                'list-bloc': {
                    'class_list': 'satisfaction',
                    'list': ['CLIENT', 'ENTREPRISE', 'SATISFACTION'],
                }
            }
        }         
    },
    'add_content': "Ajoutez le menu ",
}


data_process_management = {

    'management-process': {
        'subtitle': {
            'title': 'PROCESSUS DE MANAGEMENT',
            'src': './maitrise_RR.html'
        },
        'management-step': {
            'process-m-step1': {
                'class': 'process-m-step1',
                'src': './maitrise_RR.html',
                'description': 'Maitriser les risques et la réglémentation',
                'direction': {
                    'class': 'icon',
                    'img': {
                        'path': ['pipo/assets/LeftRightArrow.png'],
                        'description': '',
                        'class': '',
                    },
                },

            },
            'process-m-step2': {
                'class': 'process-m-step2',
                'src': './maitrise_RR.html',
                'description': 'Orientations stratégiques',
                'direction': {
                    'class': 'icon',
                    'img': {
                        'path': ['pipo/assets/LeftRightArrow.png'],
                        'description': '',
                        'class': '',
                    },
                },

            },
            'process-m-step3': {
                'class': 'process-m-step3',
                'src': './maitrise_RR.html',
                'description': 'Ecoute clients',
                'direction': {
                    'class': 'icon',
                    'img': {
                        'path': ['pipo/assets/LeftRightArrow.png'],
                        'description': '',
                        'class': '',
                    },
                },

            },
            'process-m-step4': {
                'class': 'process-m-step4',
                'src': './maitrise_RR.html',
                'description': 'Gérer le système d''informations',
                'direction': {
                    'class': 'icon',
                    'img': {
                        'path': ['pipo/assets/LeftRightArrow.png'],
                        'description': '',
                        'class': '',
                    },
                },

            },
            'process-m-step5': {
                'class': 'process-m-step5',
                'src': './maitrise_RR.html',
                'description': 'Mesurer et contrôler la satisfaction clients',
                'direction': {
                    'class': 'icon',
                    'img': {
                        'path': ['pipo/assets/RightArrow.png'],
                        'description': '',
                        'class': '',
                    },
                },

            },

        },
        
    },

}

data_process_realisation = {
    
    'realisation-process': {
        'parent': 'realisation',
        'subtitle': {
            'title': 'PROCESSUS DE REALISATION',
            'src': './maitrise_RR.html'
        },
        'realisation-step': {

            'haut': {
                'process-r-step2': {
                    'class': 'process-r-step2',
                    'src': './maitrise_RR.html',
                    'description': 'Amenager les locaux techniques',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/LeftRightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-r-step3': {
                    'class': 'process-r-step3',
                    'src': './maitrise_RR.html',
                    'description': 'Mettre en place la detection et extinctiion incendies',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/LeftRightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-r-step4': {
                    'class': 'process-r-step4',
                    'src': './maitrise_RR.html',
                    'description': 'Mettre en place la sécurité electronique (la video surveillance, le contrôle d''accès, l''alarme intrusion)',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': [''],
                            'description': '',
                            'class': '',
                        },
                    },

                },
            },
 
            'milieu': {
                'right_direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/RightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                'process-r-step0': {
                    'class': 'process-r-step0',
                    'src': './maitrise_RR.html',
                    'description': '',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/RightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-r-step1': {
                    'class': 'process-r-step1',
                    'src': './maitrise_RR.html',
                    'description': 'Etudes techniqes et Maitrise d''oeuvre',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/TripleArrowLeft.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'space': {
                    'class': 'space',
                    'src': 'note',
                    'description': 'realisation process',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/TripleArrowRight.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-r-step5': {
                    'class': 'process-r-step5',
                    'src': './maitrise_RR.html',
                    'description': 'Effectuer les services après ventes',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/RightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
            },

            'bas': {
                'process-r-step6': {
                    'class': 'process-r-step6',
                    'src': './maitrise_RR.html',
                    'description': 'Mettre en place les reseaux electriques et les reseaux de telecommunications',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/LeftRightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-r-step7': {
                    'class': 'process-r-step7',
                    'src': './maitrise_RR.html',
                    'description': 'Mettre en place les infrastructures physiques  Data Center (power cooling supervision)',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/LeftRightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },

                },
                'process-r-step8': {
                    'class': 'process-r-step8',
                    'src': './maitrise_RR.html',
                    'description': 'Mettre en place le reseau secouru (groupe electrogene), ondulé(onduleurs), solaire (panneaux solaires)',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': [''],
                            'description': '',
                            'class': '',
                        },
                    },
                },
            },
        },
    },
}

data_process_support = {
    
    'support-process': {
        'subtitle': {
            'title': 'PROCESSUS DE SUPPORT',
            'src': './maitrise_RR.html',
        },
        'support-step': {

                'process-s-step1': {
                    'class': 'process-s-step1',
                    'src': './maitrise_RR.html',
                    'description': 'Gérer les ressources humaines',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/LeftRightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-s-step2': {
                    'class': 'process-s-step2',
                    'src': './maitrise_RR.html',
                    'description': 'Acheter les biens et les services',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': ['pipo/assets/LeftRightArrow.png'],
                            'description': '',
                            'class': '',
                        },
                    },
                },
                'process-s-step3': {
                    'class': 'process-s-step3',
                    'src': './maitrise_RR.html',
                    'description': 'Gérer les ressources financières',
                    'direction': {
                        'class': 'icon',
                        'img': {
                            'path': [''],
                            'description': '',
                            'class': '',
                        },
                    },
                },
        },
    },
}













data_base_content_bloc = {
    
    'second-bloc': {
        'img1': {
            'path': ['pipo/assets/botteCasque0.jpg'],
            'description': '',
            'class': 'image-botte',
        },
        'name': 'PIPO GROUP',
        'img2': {
            'path': ['pipo/assets/Casque.png'],
            'description': '',
            'class': 'image-casque',
        },    
    },
    'add_bloc': "Ajoutez encore du contenu",
    'add_content': "Ajoutez du contenu ",
}










data_footer_list = {
    'position': 'foot',
    'footer': {
        'forums': {
            'head': 'Forums - Blogs',
            'forums': {
                'youtube': {
                    'name': "youtube",
                    'src': 'pipo/assets/Youtube0.png',
                },
                'facebook': {
                    'name': "facebook",
                    'src': 'pipo/assets/Facebook0.png',
                },
                'linkedln': {
                    'name': "linkedln",
                    'src': 'pipo/assets/Linkedln0.png',
                },
                'twitter': {
                    'name': "twitter",
                    'src': 'pipo/assets/Twitter0.png',
                },
                'instagram': {
                    'name': "instagram",
                    'src': 'pipo/assets/Instagram0.png'
                },
            }
        },
        'missions': {
            'head': 'Nos missions:',
            'missions': {
                'mission1': {
                    'description': "Etudes des systèmes énergetiques",
                    'details': ['Bâtiment Mini production hydroelectrique,', 'réseau electriques MT/BT,', 'Energie solaire,', 'Durabilité des projets d''energies.'],
                },
                'mission2': {
                    'description': "Travaux des systèmes énergetiques",
                    'details': [],
                },
                'mission3': {
                    'description': "Régulations et tarifications des systèmes énergétiques",
                    'details': [],
                },
                'mission4': {
                    'description': "Maintenance des systèmes énergétiques",
                    'details': [],
                },
            }
        },
        'contacts': {
            'head': 'CONTACTS',
            'contacts': {
                'contact1': {
                    'name': "pipo engineering",
                    'role': 'Directeur General',
                    'photo': '',
                    'details': ['pipoengi@gmail.com','psado@yahoo.com'],
                    'telephone': [620202021],
                },
                'contact2': {
                    'name': "",
                    'role': '',
                    'photo': '',
                    'details': [],
                    'telephone': [],
                },
            }
        }
    }
}





