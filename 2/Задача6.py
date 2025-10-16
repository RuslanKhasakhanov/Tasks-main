class Gun:
    def __init__(self):
        self.shots = 0
    
    def shoot(self):
        self.shots += 1
        if self.shots % 2 == 1:
            print("pif")
        else:
            print("paf")

gun = Gun()
gun.shoot()

gun = Gun()
gun.shoot()
gun.shoot()
gun.shoot()
gun.shoot()  
gun.shoot()

