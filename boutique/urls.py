from django.urls import path


from . import views

urlpatterns = [
    path('',views.liste_produits, name="liste"),
    path('ajouter/', views.ajouter_produit, name="ajouter_produit"),
    path('produit/<int:pk>/', views.detail_produit, name='detail_produit'),
    path('produit/<int:pk>/modifier/', views.modifier_produit, name='modifier_produit'),
    path('produit/<int:pk>/supprimer/', views.supprimer_produit, name='supprimer_produit'),

    path('panier/', views.afficher_panier, name='panier'),
    path('panier/ajouter/<int:pk>/', views.ajouter_au_panier, name='ajouter_au_panier'),
    path('panier/retirer/<int:produit_id>/', views.retirer_du_panier, name='retirer_du_panier'),
    path('connexion/', views.connexion, name='connexion'),
]