import random
import sys


def get_int(prompt, min_value, max_value):
	"""Läser heltalsinmatning från användaren och validerar intervall."""
	while True:
		try:
			s = input(prompt).strip()
			value = int(s)
		except ValueError:
			print("Fel: ange ett heltal.")
			continue
		if value < min_value or value > max_value:
			print(f"Ange ett tal mellan {min_value} och {max_value}.")
			continue
		return value


def spela_en_runda(minst=1, maxst=100, max_forsok=7):
	print(f"Jag tänker på ett tal mellan {minst} och {maxst}. Du har {max_forsok} försök.")
	hemligt = random.randint(minst, maxst)
	forsok = 0
	while forsok < max_forsok:
		kvar = max_forsok - forsok
		gissning = get_int(f"Gissa ett tal ({kvar} kvar): ", minst, maxst)
		forsok += 1
		if gissning == hemligt:
			print(f"Grattis! Du gissade rätt på {forsok} försök.")
			return True
		if gissning < hemligt:
			print("För lågt.")
		else:
			print("För högt.")

	print(f"Tyvärr — du har inga försök kvar. Talet var {hemligt}.")
	return False


def spela():
	print("Välkommen till Gissa talet!")
	try:
		while True:
			# Standardinställningar: 1-100 och 7 försök
			spela_en_runda(minst=1, maxst=100, max_forsok=7)
			again = input("Vill du spela igen? (j/n): ").strip().lower()
			while again not in ("j", "n"):
				again = input("Svara 'j' för ja eller 'n' för nej: ").strip().lower()
			if again == "n":
				print("Tack för att du spelade! Hej då.")
				break
	except KeyboardInterrupt:
		print("\nAvbröts av användaren. Hej då.")
		try:
			sys.exit(0)
		except SystemExit:
			pass


if __name__ == '__main__':
	spela()

