from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProduitForm
from .models import Categorie, Produit  # 👈 Importation de Categorie ajoutée ici


def liste_produits(request):
    query = request.GET.get('q', '')
    cat_id = request.GET.get('categorie', '')  # 👈 Récupère la catégorie choisie

    produits = Produit.objects.all()

    # Filtre par recherche texte (nom ou description)
    if query:
        produits = produits.filter(
            Q(nom__icontains=query) | Q(description__icontains=query)
        )

    # Filtre par catégorie
    if cat_id:
        produits = produits.filter(categorie_id=cat_id)

    categories = Categorie.objects.all()

    context = {
        'produits': produits,
        'categories': categories,
        'query': query,
        'cat_id': cat_id,
    }
    return render(request, 'boutique/liste_produits.html', context)

def ajouter_produit(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste')
    else:
        form = ProduitForm()
    return render(request, 'boutique/ajouter_produit.html', {'form': form})


def detail_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    return render(request, 'boutique/detail_produit.html', {'produit': produit})


def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, request.FILES, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('detail_produit', pk=produit.pk)
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'boutique/ajouter_produit.html', {'form': form})


def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        return redirect('liste')

    return render(request, 'boutique/confirmer_suppr.html', {'produit': produit})


def ajouter_au_panier(request, pk):
    panier = request.session.get('panier', {})
    pk_str = str(pk)

    if pk_str in panier:
        panier[pk_str] += 1
    else:
        panier[pk_str] = 1

    request.session['panier'] = panier
    return redirect('panier')


def afficher_panier(request):
    panier = request.session.get('panier', {})
    elements_panier = []
    total_general = 0

    for pk_str, quantite in panier.items():
        produit = get_object_or_404(Produit, pk=pk_str)
        sous_total = produit.prix * quantite
        total_general += sous_total
        elements_panier.append({
            'produit': produit,
            'quantite': quantite,
            'sous_total': sous_total,
        })

    context = {
        'elements_panier': elements_panier,
        'total_general': total_general,
    }
    return render(request, 'boutique/panier.html', context)


def retirer_du_panier(request, produit_id):
    panier = request.session.get('panier', {})
    produit_id_str = str(produit_id)

    if produit_id_str in panier:
        del panier[produit_id_str]
        request.session['panier'] = panier

    return redirect('panier')  # <-- On met 'afficher_panier' ici !
def connexion(request):
    return render(request, 'boutique/connexion.html')
    


