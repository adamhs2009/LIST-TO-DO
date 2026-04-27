from colorama import Fore
from abc import ABCMeta,abstractmethod
class Task(metaclass = ABCMeta):
	task = []
	@classmethod
	def menu(cls):
		print(Fore.BLUE,"\t TO DO LIST ")
		print(Fore.WHITE,"\n\t 1-add a mission\n\t 2-missions done\n\t 3-show the missions\n\t 4-exit")
class Task_manger:
	@classmethod
	def missons_controle(cls):
		mission_ask = input(" \n \n what u wanna do?(chose the number):  ")
		if mission_ask == "1":
			mission_add =input("enter the mission: ")
			if mission_add in Task.task:
				print(Fore.RED,"\n \n this mission already in the list :)\n \n  ")
			elif mission_add.isdigit():
				print(Fore.RED,"\n \nsorry we dont accept numbers as a mission \n \n")
			else:
				Task.task.append(mission_add)
		elif mission_ask == "2":
			done_name = input("what the name of the misson: ")
			if done_name in  Task.task:
				Task.task.remove(done_name)
				print(Fore.GREEN,"\n \n Done!! \n \n")
			elif done_name not in Task.task:
				print(Fore.RED,"\n \n sorry but the name of mission not in the list :( \n \n ")
		elif mission_ask == "3":
			print(Fore.YELLOW,Task.task)
		elif mission_ask == "4":
			print(" \n \n Bye \n \n")
			exit()
		else:
			print(Fore.RED,"\n \n invalid input\n \n \n")
	
while True:
	Task.menu()
	Task_manger.missons_controle()
