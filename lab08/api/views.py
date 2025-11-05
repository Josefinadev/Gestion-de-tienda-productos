from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

productos = [
    {"codigo": 1, "descripcion": "Coca Cola", "precio": 2.33},
    {"codigo": 2, "descripcion": "Fanta", "precio": 1.7}
]

@csrf_exempt
def lista_productos(request):
    if request.method == 'GET':
       
        return JsonResponse(productos, safe=False)

    elif request.method == 'POST':
        try:
            
            data = json.loads(request.body)
            print("Producto recibido:", data)

           
            if not all(key in data for key in ("codigo", "descripcion", "precio")):
                return JsonResponse({"error": "Datos incompletos"}, status=400)

            
            productos.append(data)

            
            return JsonResponse({
                "mensaje": "Producto agregado correctamente",
                "producto": data
            }, status=201)

        except Exception as e:
            print("Error en POST:", e)
            return JsonResponse({"error": str(e)}, status=400)

    else:
        return JsonResponse({"error": "Método no permitido"}, status=405)
