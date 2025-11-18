from model_ml.Model_ml import ModeloML

class InterfazTexto:
    def __init__(self):
        self.modelo = ModeloML()

    def pedir_num(self, nombre):
        while True:
            try:
                return float(input(f"Ingrese {nombre}: "))
            except ValueError:
                print("Valor inválido. Ingrese un número.")

    def pedir_cat(self, nombre, opciones):
        print(f"\nSeleccione {nombre}:")
        for code in opciones:
            print(f" {code}")
        while True:
            try:
                valor = int(input("Seleccione código: "))
                if valor in opciones:
                    return valor
                print("Opción no válida.")
            except ValueError:
                print("Ingrese un número entero válido.")

    def iniciar(self):
        print("\n===== PREDICTOR DE CULTIVOS =====\n")

        datos = {}

        # Variables numéricas
        campos_numericos = [
            "N", "P", "K", "temperature", "humidity", "ph", "rainfall",
            "soil_moisture", "sunlight_exposure", "wind_speed",
            "co2_concentration", "organic_matter", "irrigation_frequency",
            "crop_density", "pest_pressure", "fertilizer_usage",
            "urban_area_proximity", "frost_risk", "water_usage_efficiency"
        ]

        for campo in campos_numericos:
            datos[campo] = self.pedir_num(campo)

        datos["soil_type"] = self.pedir_cat("soil_type (codificado)", [1, 2, 3])

        datos["growth_stage"] = self.pedir_cat("growth_stage (codificado)", [1, 2, 3])

        datos["water_source_type"] = self.pedir_cat("water_source_type (codificado)", [1, 2, 3])

        pred = self.modelo.predecir(datos)
        print("\n===============================\n")
        print(f"PREDICCIÓN DEL MODELO: {pred}")
        print("\n===============================\n")