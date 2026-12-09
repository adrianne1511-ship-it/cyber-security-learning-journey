
for i in range(1, 4):
    print("Outer loop:", i)

    for j in range(1, 6):
        if j == 2:
            print("Continue: skipping", j)
            continue

        if j == 4:
            print("Break: stopping inner loop")
            break

        print("Inner loop:", j)

    print("End of inner loop")

print("End of program")
