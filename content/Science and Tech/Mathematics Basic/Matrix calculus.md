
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

  
  

## For example

### Simple linear example

We can write the relationship between $i_D$ , $i_S$ & $v_D$ $v_S$

by 2 scale functions

  

$$

\begin{aligned} i_{DL}:\ & v_D,\ v_S \rightarrow i_{DL} : i_{DL}= g_D v_D + 0 \cdot v_S - g_D v_{DD} \\ i_{SL}:\ & v_D,\ v_S \rightarrow i_{SL}: i_{SL} = 0 \cdot v_D + g_S v_S + 0A \end{aligned}

$$

  

We can also write this relationship by a single matrix-vector function:

$$

\mathbf{i}_L : \begin{bmatrix} v_D \\ v_S \end{bmatrix} \rightarrow \begin{bmatrix} i_{DL} \\ i_{SL} \end{bmatrix} : \begin{bmatrix} i_{DL} \\ i_{SL} \end{bmatrix} = \begin{bmatrix} g_D & 0 \\ 0 & g_S \end{bmatrix} \begin{bmatrix} v_D \\ v_S \end{bmatrix} + \begin{bmatrix} -g_D V \\ 0 A \end{bmatrix}

$$

  
### Unlinear example
For another nonlinear situation

We can use the combination of of linear function and linear part

  

$$

\begin{aligned} i_{DUL}:\ & v_D,\ v_S \rightarrow i_{DUL} : i_{DUL}= + f(v_D , v_S) \\ i_{SUL}:\ & v_D,\ v_S \rightarrow i_{SUL}: i_{SUL} = -f(v_D , v_S) \end{aligned}

$$

  

We can also write this relationship by a single matrix-vector function

  

$$

\mathbf{i}_{UL} : \begin{bmatrix} v_D \\ v_S \end{bmatrix} \rightarrow \begin{bmatrix} i_{DUL} \\ i_{SUL} \end{bmatrix} : \begin{bmatrix} i_{DUL} \\ i_{SUL} \end{bmatrix} =   \begin{bmatrix} 1 \\ -1 \end{bmatrix} f \left( \begin{bmatrix} 0 & -1 \\ 1 & -1 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} v_D \\ v_S \end{bmatrix} + \begin{bmatrix} V_G \\ 0V \\ 0V \end{bmatrix} \right)

$$
# Use matrix and vector to represent function

total derivative + matrix times matrix principle
## definition of Jacobian matrix$$\left(\frac{\partial ij s}{\partial vk s}\right){ij} = \frac{\partial ij s}{\partial v_k s}, \quad i = 0, s, \ j = 0, P$$其中 $i = 0.5$（存疑），$i = 0, P$

We want to determine the specific value of (i) (ii) function another set of scale variablesIf set of scale variables can be written as ship by several multivariate scale function

If we represent these represent relation ship by matrix vector function in this case, we these relationship by by matrix put convenience.we can also e prese in example J by is scale multivariate functions we can write the relationship between is a we can to:- ti: to:- ship by single matrix vector function

two exp

1 linear part (恰好可以写成线性矩阵乘法的形式)
2 unlinear part

# Use matrix and vector to represent derivative

repesent by scale multivariate functions: $y_i = f_i(x_1, x_2 \cdots x_n)$

we can represent its differential by several scale multivariate functions 
through [[Scale Calculus#9.3 Total differential]]

$$dy_i = \frac{\partial f_i}{\partial x_1}dx_1 + \frac{\partial f_i}{\partial x_2}dx_2 + \cdots \frac{\partial f_i}{\partial x_n}dx_n$$

(Suprisingly , first-order derivative can be written in linear form!)

So we can also we represent differential by single matrix vector function

$$
\begin{bmatrix}
dy_1 \\
\vdots \\
dy_m
\end{bmatrix}
=
\begin{bmatrix}
\frac{\partial f_1}{\partial x_1} & \frac{\partial f_1}{\partial x_2} & \cdots & \frac{\partial f_1}{\partial x_n} \\
\frac{\partial f_m}{\partial x_1} & \frac{\partial f_m}{\partial x_2} & \cdots & \frac{\partial f_m}{\partial x_n}
\end{bmatrix}
\begin{bmatrix}
dx_1 \\
\vdots \\
dx_n
\end{bmatrix}
$$

and we define the 
$$
\begin{bmatrix}
\frac{\partial f_1}{\partial x_1} & \frac{\partial f_1}{\partial x_2} & \cdots & \frac{\partial f_1}{\partial x_n} \\
\frac{\partial f_m}{\partial x_1} & \frac{\partial f_m}{\partial x_2} & \cdots & \frac{\partial f_m}{\partial x_n}
\end{bmatrix}
$$ as Jacob matrix, also can written in [???]

The elements in Jacob matrix satisfy this :
$\left( \frac{ \partial \mathbf{y}}{ \partial \mathbf{x}} \right)_{ij} = \frac{\partial y_{i}}{\partial x_{j}}$

$y_i$ can be written in multivariate scale function with $x_j$


# Some other thing


你问到点子上了：**那 4 个标量偏导数拼成一个 $2\times 2$ 矩阵，绝对不是巧合，而是有一套明确的运算规则。** 这套规则通常叫**矩阵微积分（Matrix Calculus）**，或者向量微积分里的**雅可比矩阵（Jacobian Matrix）**定义。本科把微积分和线性代数分开教，确实经常漏掉这座桥。

下面我专门给你补这座桥。

---

## 1. 为什么是“排列组合”？——因为要写成矩阵乘向量

你白板上已经分别算出了 4 个标量偏导：
$$
\frac{\partial i_D}{\partial v_D},\quad \frac{\partial i_D}{\partial v_S},\quad
\frac{\partial i_S}{\partial v_D},\quad \frac{\partial i_S}{\partial v_S}
$$

现在把输出和输入都看成向量：
$$
\mathbf{i}=\begin{bmatrix}i_D\\ i_S\end{bmatrix},\qquad
\mathbf{v}=\begin{bmatrix}v_D\\ v_S\end{bmatrix}
$$

微积分里，多元函数的全微分[[Scale Calculus#9.3 Total differential]]是：
$$
di_D=\frac{\partial i_D}{\partial v_D}dv_D+\frac{\partial i_D}{\partial v_S}dv_S
$$
$$
di_S=\frac{\partial i_S}{\partial v_D}dv_D+\frac{\partial i_S}{\partial v_S}dv_S
$$

把这两行**写成矩阵乘向量的形式**
[[Linear Algebra#matrix times vector]]
[[Linear Algebra#matrix times matrix(including composite operation)]]：
$$
\begin{bmatrix}di_D\\ di_S\end{bmatrix}
=
\begin{bmatrix}
\dfrac{\partial i_D}{\partial v_D} & \dfrac{\partial i_D}{\partial v_S}\\
\dfrac{\partial i_S}{\partial v_D} & \dfrac{\partial i_S}{\partial v_S}
\end{bmatrix}
\begin{bmatrix}dv_D\\ dv_S\end{bmatrix}
$$

所以矩阵的位置就被**矩阵乘向量的规则**唯一确定了：

- **行**对应输出分量（第 1 行是 $i_D$，第 2 行是 $i_S$）；
- **列**对应输入分量（第 1 列是 $v_D$，第 2 列是 $v_S$）。

写成符号就是：
$$
\left(\frac{\partial \mathbf{i}}{\partial \mathbf{v}}\right)_{ij}
=
\frac{\partial i_i}{\partial v_j}
$$
这就是雅可比矩阵的定义。于是：
$$
d\mathbf{i}=\frac{\partial \mathbf{i}}{\partial \mathbf{v}}d\mathbf{v}
$$

你白板上的 4 个数按这个规则排进去，自然就是：
$$
\frac{\partial \mathbf{i}}{\partial \mathbf{v}}
=
\begin{bmatrix}
g_{ds} & -(g_m+g_{ds}+g_{mb})\\
-g_{ds} & g_s+g_m+g_{ds}+g_{mb}
\end{bmatrix}_{\text{非线性部分还要加 }G}
$$
不是巧合，是定义和乘法规则强制的结果。

---

## 2. 为什么不是“反过来排”？

因为约定的是**分子布局（numerator layout）**，也就是：

- 输出向量在分子，输出有几个分量，矩阵就有几行；
- 输入向量在分母，输入有几个分量，矩阵就有几列。

这样写的好处是链式法则特别顺：
$$
\frac{\partial \mathbf{z}}{\partial \mathbf{x}}
=
\frac{\partial \mathbf{z}}{\partial \mathbf{y}}
\frac{\partial \mathbf{y}}{\partial \mathbf{x}}
$$
就是普通矩阵乘法。

如果你反过来把输入当行、输出当列，也能定义，但链式法则会变成转置，容易乱。电路和优化里基本都用分子布局。

---

## 3. 和你白板上的 $a g^T B$ 完全对上

你的非线性部分是：
$$
\mathbf{i}_{\rm NL}
=
a\,f(\mathbf{w}),
\qquad
\mathbf{w}=B\mathbf{v}+c
$$
其中：
$$
a=\begin{bmatrix}1\\-1\end{bmatrix},\quad
\mathbf{w}=\begin{bmatrix}v_{GS}\\v_{DS}\\v_{BS}\end{bmatrix}
$$

根据链式法则：
$$
\frac{\partial \mathbf{i}_{\rm NL}}{\partial \mathbf{v}}
=
\frac{\partial \mathbf{i}_{\rm NL}}{\partial \mathbf{w}}
\frac{\partial \mathbf{w}}{\partial \mathbf{v}}
$$

### 第一块：输出对中间变量
$$
\frac{\partial \mathbf{i}_{\rm NL}}{\partial \mathbf{w}}
=
a\cdot
\frac{\partial f}{\partial \mathbf{w}}
$$
这里 $\frac{\partial f}{\partial \mathbf{w}}$ 是标量对三维向量求导，按规则是一个 **$1\times 3$ 行向量**：
$$
\frac{\partial f}{\partial \mathbf{w}}
=
\begin{bmatrix}g_m & g_{ds} & g_{mb}\end{bmatrix}
=:g^T
$$
而 $a$ 是 $2\times 1$ 列向量。两者相乘是外积：
$$
a g^T
=
\begin{bmatrix}1\\-1\end{bmatrix}
\begin{bmatrix}g_m&g_{ds}&g_{mb}\end{bmatrix}
=
\begin{bmatrix}
g_m&g_{ds}&g_{mb}\\
-g_m&-g_{ds}&-g_{mb}
\end{bmatrix}
$$
这是一个 $2\times 3$ 矩阵，表示“每个输出对每个控制电压的灵敏度”。

### 第二块：中间变量对节点电压
$$
\frac{\partial \mathbf{w}}{\partial \mathbf{v}}=B
$$
你的 $B$ 是 $3\times2$：
$$
B=
\begin{bmatrix}
0&-1\\
1&-1\\
0&-1
\end{bmatrix}
$$
每一行是 $v_{GS},v_{DS},v_{BS}$ 对 $v_D,v_S$ 的偏导。

### 相乘：
$$
\frac{\partial \mathbf{i}_{\rm NL}}{\partial \mathbf{v}}
=
a g^T B
$$
$2\times3$ 乘 $3\times2$ 得 $2\times2$。这就是你白板上那 4 个标量偏导矩阵化的来源，也是你底部问题里那 4 个元素排列组合的原因。

---

## 4. 为什么你算出来的 4 个标量刚好能这样排？

因为你的 $f$ 只通过三个标量组合 $v_{GS},v_{DS},v_{BS}$ 依赖 $v_D,v_S$。所以：

$$
\frac{\partial i_D}{\partial v_D}
=
a_1
\left(
g_m\frac{\partial v_{GS}}{\partial v_D}
+
g_{ds}\frac{\partial v_{DS}}{\partial v_D}
+
g_{mb}\frac{\partial v_{BS}}{\partial v_D}
\right)
$$
这里 $a_1=1$。

同理其他三个。写成矩阵就是 $a$ 乘 $g^T$ 乘 $B$。所以每个元素里都是 $g_m,g_{ds},g_{mb}$ 的不同线性组合，再带上 $a_i$ 的正负号。你看到的“排列组合”，就是矩阵乘法展开后的结果。

---

## 5. 微积分与线性代数在这里的分工

- **微积分**告诉你：偏导数是什么，链式法则是什么，全微分怎么线性化。
- **线性代数**告诉你：多个线性方程怎么用矩阵乘向量表示，两个线性映射复合怎么用矩阵相乘表示。
- **桥梁**就是雅可比矩阵的定义：
  $$
  (J)_{ij}=\frac{\partial y_i}{\partial x_j}
  $$
  它把“偏导数”排成一个线性算子矩阵。

所以你可以把 $\frac{\partial \mathbf{i}}{\partial \mathbf{v}}$ 理解成：**在直流工作点附近，输入电压的微小变化 $d\mathbf{v}$ 如何通过一个线性映射变成输出电流的微小变化 $d\mathbf{i}$**。这个线性映射的矩阵就是雅可比矩阵。

---

## 6. 一个建议：以后看到 $\partial \mathbf{y}/\partial \mathbf{x}$ 先问形状

规则：
- 分子 $\mathbf{y}$ 有 $m$ 个分量 $\Rightarrow$ $m$ 行；
- 分母 $\mathbf{x}$ 有 $n$ 个分量 $\Rightarrow$ $n$ 列；
- 所以 $\partial \mathbf{y}/\partial \mathbf{x}$ 是 $m\times n$。

在你的例子里：
- $\mathbf{i}$ 是 $2\times1$，$\mathbf{v}$ 是 $2\times1$，所以导数 $2\times2$；
- $\mathbf{w}$ 是 $3\times1$，所以 $\partial \mathbf{w}/\partial \mathbf{v}$ 是 $3\times2$，就是 $B$；
- $f$ 是标量，对 $\mathbf{w}$ 求导是 $1\times3$ 行向量 $g^T$。

这样你就不会觉得“莫名其妙排成矩阵”了，形状是由输入输出维数决定的。


 