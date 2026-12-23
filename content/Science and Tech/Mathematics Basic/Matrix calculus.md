 
A set of scale variables can be written as a scale function of another set of scale variables
In this case, we can represent this correspondence relationship by several multivariate scale functions
  
Just like this
$$
\begin{aligned} y_{i}:\ & x_1,\ x_2 \ \cdots \ x_n \rightarrow y_i : y_{i}= y(x_1,\ x_2 \ \cdots \ x_n)  \end{aligned}
$$
  
But for convenience, we can also represent this relationship by a single matrix-vector function
  
just like
  
$$
\mathbf{Y}: \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix} \rightarrow \begin{bmatrix} y_1 \\ y_2 \\ \vdots \\ y_m \end{bmatrix}
$$
### Linear situation  


For example
We can write the relationship between $i_D$ , $i_S$ & $v_D$ $v_S$
by 2 scale functions
  
$$
\begin{aligned} i_{DL}:\ & v_D,\ v_S \rightarrow i_{DL} : i_{DL}= g_D v_D + 0 \cdot v_S - g_D v_{DD} \\ i_{SL}:\ & v_D,\ v_S \rightarrow i_{SL}: i_{SL} = 0 \cdot v_D + g_S v_S + 0A \end{aligned}
$$
  
We can also write this relationship by a single matrix-vector function:
$$
\mathbf{i}_L : \begin{bmatrix} v_D \\ v_S \end{bmatrix} \rightarrow \begin{bmatrix} i_{DL} \\ i_{SL} \end{bmatrix} : \begin{bmatrix} i_{DL} \\ i_{SL} \end{bmatrix} = \begin{bmatrix} g_D & 0 \\ 0 & g_S \end{bmatrix} \begin{bmatrix} v_D \\ v_S \end{bmatrix} + \begin{bmatrix} -g_D V \\ 0 A \end{bmatrix}
$$
  
### Nonlinear situation

For another nonlinear situation
We can use the combination of of linear function and linear part
  
$$
\begin{aligned} i_{DUL}:\ & v_D,\ v_S \rightarrow i_{DUL} : i_{DUL}= + f(v_D , v_S) \\ i_{SUL}:\ & v_D,\ v_S \rightarrow i_{SUL}: i_{SUL} = -f(v_D , v_S) \end{aligned}
$$
  
We can also write this relationship by a single matrix-vector function
  
$$
\mathbf{i}_{UL} : \begin{bmatrix} v_D \\ v_S \end{bmatrix} \rightarrow \begin{bmatrix} i_{DUL} \\ i_{SUL} \end{bmatrix} : \begin{bmatrix} i_{DUL} \\ i_{SUL} \end{bmatrix} =   \begin{bmatrix} 1 \\ -1 \end{bmatrix} f \left( \begin{bmatrix} 0 & -1 \\ 1 & -1 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} v_D \\ v_S \end{bmatrix} + \begin{bmatrix} V_G \\ 0V \\ 0V \end{bmatrix} \right)
$$





