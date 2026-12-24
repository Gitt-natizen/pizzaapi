from rest_framework.generics import ListAPIView, RetrieveAPIView
from .models import Pizza
from .serializers import PizzaSerializer


class PizzaListApi(ListAPIView):
    serializer_class = PizzaSerializer

    def get_queryset(self):
        pizzas = Pizza.objects.all()

        search = self.request.GET.get(
            "search", ""
        ).strip().lower()

        if search:
            results = []

            for pizza in pizzas:
                texte = pizza.name + " " + " ".join(
                    pizza.ingredients
                )

                if search in texte.lower():
                    results.append(pizza.pk)

            return pizzas.filter(pk__in=results)

        return pizzas


class PizzaDetailApi(RetrieveAPIView):
    queryset = Pizza.objects.all()
    serializer_class = PizzaSerializer
