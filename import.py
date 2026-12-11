import turtle

kenar_sayisi=5
donme_acisi=360/kenar_sayisi
kalem=turtle.Turtle()

for sira in range(kenar_sayisi):
    kalem.forward(80)
    kalem.right(donme_acisi)

turtle.done()
