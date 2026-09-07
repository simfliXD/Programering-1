print("För att beräkna arean av trangeln behöver du ange:")
höjd = abs(float(input("Höjd: ")))
bredd = abs(float(input("Bredd: ")))

def beräkna_area(bredd, höjd):
	return bredd * höjd / 2

print(f"Arean av triangeln är {beräkna_area(bredd, höjd)}")
