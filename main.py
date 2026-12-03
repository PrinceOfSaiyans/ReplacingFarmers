do_a_flip()
clear()
pet_the_piggy()
while True:
# 	if can_harvest():
# 	harvest()
	change_hat(Hats.Straw_Hat)
	if (get_entity_type() == Entities.Grass) and (get_ground_type() == Grounds.Grassland):
		for ia in range(get_world_size()):
# 			pet_the_piggy()
			for ja in range(get_world_size()):
# 			if ja < get_world_size:
# 			pet_the_piggy()
				if can_harvest():
					harvest()
					plant(Entities.Bush)
# 					ja++
				move(North)
			move(East)
	
	change_hat(Hats.Green_Hat)
	if get_entity_type() == (Entities.Bush or Entities.Tree):
		for ib in range(get_world_size()):
			for jb in range(get_world_size()):
				if can_harvest():
					harvest()
					till()
					plant(Entities.Carrot)
				move(North)
			move(East)
 			
	change_hat(Hats.Carrot_Hat)
	if get_entity_type() == Entities.Carrot:
		for ic in range(get_world_size()):
			for jc in range(get_world_size()):
				if can_harvest():
					harvest()
# 					till()
					if ic % 2 == 0 and jc % 2 == 0:
						plant(Entities.Tree)
						use_item(Items.Water)
					if ic % 2 == 0 and jc % 2 == 1:
						plant(Entities.Bush)
					if ic % 2 == 1 and jc % 2 == 0:
						plant(Entities.Bush)
					if ic % 2 == 1 and jc % 2 == 1:
						plant(Entities.Tree)
						use_item(Items.Water)
# 					plant(Entities.Carrot)
				move(North)
			move(East)
# 		till()

	change_hat(Hats.Tree_Hat)
	if get_entity_type() == Entities.Tree:
		for id in range(get_world_size()):
			for jd in range(get_world_size()):
				if can_harvest():
					harvest()
# 					till()
					plant(Entities.Pumpkin)
				move(North)
			move(East)
			
	change_hat(Hats.Pumpkin_Hat)
	high_petal_counter = 0
	for xx in range(4):
		if xx == 3:
			print(get_entity_type())
# 	if (get_entity_type() == Entities.Pumpkin and x < 3):
		for ie in range(get_world_size()):
			for je in range(get_world_size()):
				if (get_entity_type() == Entities.Pumpkin and xx < 3):
					pass
				elif (get_entity_type() == Entities.Pumpkin and xx == 3):
# 				print(get_entity_type())
					if can_harvest():
						harvest()
# 						till()
						plant(Entities.Sunflower)
						if high_petal_counter <= measure():
								high_petal_counter = measure()
					else:
# 						till()
						plant(Entities.Sunflower)
						if high_petal_counter <= measure():
								high_petal_counter = measure()
				elif (xx == 3):
# 					till()
					plant(Entities.Sunflower)
					if high_petal_counter <= measure():
						high_petal_counter = measure()
				else:
					plant(Entities.Pumpkin)
				move(North)
			move(East)
	
	change_hat(Hats.Sunflower_Hat)
	if get_entity_type() == Entities.Sunflower:
# 		high_petal_counter2 = 0
		for loopy in range(2):
			for looper in range(2):
				for eg in range(get_world_size()):
					for jg in range(get_world_size()):
						if ((measure() == high_petal_counter) and (looper < 1)):
							if can_harvest():
									harvest()
									plant(Entities.Sunflower)
# 									if high_petal_counter <= measure():
# 										high_petal_counter = measure()
						elif (looper == 1) and (loopy < 1):
							if can_harvest():
									harvest()
									plant(Entities.Sunflower)
									if high_petal_counter <= measure():
										high_petal_counter = measure()	
						elif (looper == 1) and (loopy == 1):
							if can_harvest():
									harvest()
									plant(Entities.Cactus)
						else:
							pass
						move(North)
					move(East)
	
	change_hat(Hats.Cactus_Hat)
	if get_entity_type() == Entities.Cactus:
		for xy in range(get_world_size() + 1):
			for eha in range(get_world_size()):
				for jha in range(get_world_size()):
					if measure() >= measure(North):
						swap(North)
					else:
						pass
					move(North)
				move(East)
			for ehb in range(get_world_size()):
				for jhb in range(get_world_size()):
					if measure() >= measure(East):
						swap(East)
					else:
						pass
					move(East)
				move(North)
		for eh in range(get_world_size()):
			for jh in range(get_world_size()):
				if can_harvest():
					harvest()
					plant(Entities.Grass)
# 					till()
# 					plant(Entities.Sunflower)
				else:
					plant(Entities.Grass)
# 					till()
				move(North)
			move(East)
			
	change_hat(Hats.Gray_Hat)
	if (get_entity_type() == Entities.Grass) and (get_ground_type() == Grounds.Soil):
		companionDatabase = {}
		for iia in range(get_world_size()):
			for jia in range(get_world_size()):
				champignon = get_companion()
				companionDatabase[champignon [1]] = champignon [0]
# 				print(companionDatabase[champignon [1]])
# 		traverser = []
# 		traverser.append(champignon [0])
				move(North)
			move(East)
		for iib in range(get_world_size()):
			for jib in range(get_world_size()):
				coordinates = get_pos_x(), get_pos_y()
# 				print(coordinates)
				if coordinates in companionDatabase:
					if companionDatabase[coordinates] != None:
						plant(companionDatabase[coordinates])
					else:
						pass
				else:
					pass
				move(North)
			move(East)
		for iic in range(get_world_size()):
			for jic in range(get_world_size()):
				if can_harvest():
					harvest()
					till()
				else:
					till()
				move(North)
			move(East)