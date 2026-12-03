## IMPORT LIBRARIES
from random  import randint
from sklearn.linear_model import LinearRegression

# STEP 1: CREATE TRAINING DATA -100 EXAMPLES

TRAIN_SET_LIMIT = 1000
TRAIN_SET_COUNT = 100

TRAIN_INPUT = list ()
TRAIN_OUTPUT = list ()
for i in range (TRAIN_SET_COUNT):
    a = randint(0, TRAIN_SET_LIMIT)
    b = randint(0, TRAIN_SET_LIMIT)
    c = randint(0,TRAIN_SET_LIMIT)
    d = randint(0,TRAIN_SET_LIMIT)
    

    op = (7*a) + (3*b) + (4*c)  +(9*d)
    TRAIN_INPUT.append([a, b, c, d])
    TRAIN_OUTPUT.append(op)

#STEP 2: CREATE TESTING DATA - 1 NEW EXAMPLE
    # a =10, b = 20 , c = 30 d = 40

X_TEST = [[10, 20, 30, 40]]

#STEP 3: TRAIN THE MODEL
predictor =LinearRegression(n_jobs=-1)
predictor.fit(X=TRAIN_INPUT, y=TRAIN_OUTPUT)

#STEP 4 TEST THE MODEL
outcome = predictor.predict(X=X_TEST)
coefficients = predictor.coef_

# STEP 5 DISPLAY RESULTS

print("predictd Output:", outcome[0])
print("Modelcoefficients:", coefficients)
print("Model Intercept:", predictor.intercept_)
