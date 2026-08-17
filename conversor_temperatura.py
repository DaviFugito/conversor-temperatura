def celsius_para_fahrenheit(celsius):
    """Converte uma temperatura de Celsius para Fahrenheit."""
    return (celsius * 9 / 5) + 32


def celsius_para_kelvin(celsius):
    """Converte uma temperatura de Celsius para Kelvin."""
    return celsius + 273.15


def fahrenheit_para_celsius(fahrenheit):
    """Converte uma temperatura de Fahrenheit para Celsius."""
    return (fahrenheit - 32) * 5 / 9


def kelvin_para_celsius(kelvin):
    """Converte uma temperatura de Kelvin para Celsius."""
    return kelvin - 273.15


print("=== CONVERSOR DE TEMPERATURA ===")
print("1 - Celsius para Fahrenheit")
print("2 - Celsius para Kelvin")
print("3 - Fahrenheit para Celsius")
print("4 - Kelvin para Celsius")

opcao = input("Escolha uma opção: ")

# Converte o valor digitado de texto (string) para número decimal (float).
temperatura = float(input("Digite a temperatura: "))

if opcao == "1":
    resultado = celsius_para_fahrenheit(temperatura)
    print(f"Resultado: {resultado:.2f} °F")

elif opcao == "2":
    resultado = celsius_para_kelvin(temperatura)
    print(f"Resultado: {resultado:.2f} K")

elif opcao == "3":
    resultado = fahrenheit_para_celsius(temperatura)
    print(f"Resultado: {resultado:.2f} °C")

elif opcao == "4":
    resultado = kelvin_para_celsius(temperatura)
    print(f"Resultado: {resultado:.2f} °C")

else:
    print("Opção inválida.")
