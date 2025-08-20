def converter_celsius_para_fahrenheit (c):
    converter_celsius_para_fahrenheit = c*1.8+32
    return converter_celsius_para_fahrenheit

c = float(input("Digite a temperatura em Celsius: "))
print(f"A temperatura convertida para Fahrenheit é {converter_celsius_para_fahrenheit(c)}")
