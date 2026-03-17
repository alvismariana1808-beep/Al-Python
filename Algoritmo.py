correo="adso"
prom=0
contraseña=3174404
con=0
cont=0
promo1=0
for i in range (1,4):
    correo=input("correo: ")
    contraseña=int(input("contraseña: "))
    if correo=="adso" and contraseña==3174404:
        print("inicio de sesion")
        grade=int(input("cantidad de grados" ))
        for i in range(grade):
            for i in range (5):
                asig=input("asignatura destacable ")
                N=int(input("cantidad de estudiantes de la materia"))
                for i in range(N):
                    nombre=("escriba su nombre ")
                    genero=("su genero")
                    if genero=="mujer":
                        cont=cont+1
                    elif genero=="hombre":
                        con=con+1
                    nota1=float(input("su nota1 "))
                    nota2=float(input("su nota2 "))
                    nota3=float(input("su nota3 "))
                    prom=nota1*0.3+nota2*0.3+nota3*0.4
                    print(f"{nombre}su promedio para esta materia {asig} es")
                    if prom>3.0:
                        print("aprobo")
                    else:
                        print("reprobo")
                    prom1=prom1+prom
                    com=com+1
                    if com==N:
                        pg=prom*100/N6
        break
    else:
        print("usuario invalido",i)
