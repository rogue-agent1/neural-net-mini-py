#!/usr/bin/env python3
"""Minimal neural network in 50 lines."""
import random,math
class NeuralNet:
    def __init__(self,layers):
        self.weights=[];self.biases=[]
        for i in range(len(layers)-1):
            self.weights.append([[random.gauss(0,0.5) for _ in range(layers[i])] for _ in range(layers[i+1])])
            self.biases.append([0]*layers[i+1])
    def forward(self,x):
        for w,b in zip(self.weights,self.biases):
            x=[max(0,sum(w[j][i]*x[i] for i in range(len(x)))+b[j]) for j in range(len(w))]
        return x
