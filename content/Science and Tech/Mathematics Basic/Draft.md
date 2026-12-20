以下是可以直接在 Obsidian 中渲染的 Markdown 格式笔记，内容总结了向量正交分解、傅立叶级数与傅立叶变换的关系：

  

向量正交分解、傅立叶级数与傅立叶变换的联系

  

1. 线性代数中的正交向量分解

• 性质：有限且离散维度

• 描述：

在有限维向量空间中，有一组正交基向量，任意向量可以通过这些正交基的线性组合表示。

$$ \vec{v} = c_1 \vec{e}_1 + c_2 \vec{e}_2 + \dots + c_n \vec{e}_n $$

其中 为正交基， 为对应的系数。

  

2. 周期函数的傅立叶级数展开

• 性质：无限但离散维度

• 描述：

对于周期函数 ，可以将其展开为一组离散的正交基函数（三角函数或复指数函数）：

$$ f(x) = \sum_{n=-\infty}^{\infty} c_n e^{i n \omega_0 x}, \quad \omega_0 = \frac{2\pi}{T} $$

其中 是正交基， 是傅立叶系数。

• 离散性：基函数对应的频率 是离散的。

  

3. 非周期函数的傅立叶变换

• 性质：无限且连续维度

• 描述：

对于非周期函数 ，可以将其展开为连续的正交基函数（复指数函数）：

$$ f(x) = \frac{1}{2\pi} \int_{-\infty}^{\infty} F(\omega) e^{i \omega x} d\omega $$

其中 是正交基， 是傅立叶变换。

• 连续性：基函数的频率 是连续的。

  

4. 三者的联系

1. 有限离散维度：

• 线性代数中的正交向量分解。

• 空间基向量有限。

2. 无限离散维度：

• 傅立叶级数（周期函数展开）。

• 空间基函数是离散的三角函数或复指数函数，频率 离散。

3. 无限连续维度：

• 傅立叶变换（非周期函数展开）。

• 空间基函数是连续的复指数函数，频率 连续分布。

  

5. 直观总结

  

数学中向量空间的“维度”逐步推广为：

1. 有限离散维度：线性代数的正交向量分解。

2. 无限离散维度：傅立叶级数展开（周期函数）。

3. 无限连续维度：傅立叶变换（非周期函数）。

  

这种推广体现了数学的抽象与统一，将有限维向量空间的正交分解推广到函数空间的正交分解，函数空间本质上是“无穷维度”的。

  

这份笔记结构清晰，能够直接在 Obsidian 中正确渲染，公式也符合 LaTeX 规范。

当然可以！以下是直接渲染公式的 Obsidian Markdown 笔记：

  

为什么对函数作傅立叶变换能解数学物理方程？

  

1. 数学物理方程的特征

  

数学物理方程通常是线性偏微分方程，例如：

• 波动方程：

$$

\frac{\partial^2 u}{\partial t^2} - c^2 \nabla^2 u = 0

$$

• 热传导方程：

$$

\frac{\partial u}{\partial t} - \kappa \nabla^2 u = 0

$$

• 拉普拉斯方程：

$$

\nabla^2 u = 0

$$

  

这些方程的特点是包含空间和时间变量的导数项，线性性质使傅立叶变换能够有效简化它们。

  

2. 傅立叶变换的作用

  

傅立叶变换将函数从时空域转化到频域，在频域中，微分运算变成了乘法运算。

  

微分的傅立叶变换性质

  

设 的傅立叶变换为 ，则：

• 一阶导数：

$$

\mathcal{F} \left( \frac{\partial u}{\partial x} \right) = i\omega \hat{u}(\omega, t)

$$

• 二阶导数：

$$

\mathcal{F} \left( \frac{\partial^2 u}{\partial x^2} \right) = -\omega^2 \hat{u}(\omega, t)

$$

  

3. 具体步骤

  

以波动方程为例：

$$

\frac{\partial^2 u}{\partial t^2} - c^2 \frac{\partial^2 u}{\partial x^2} = 0

$$

  

1. 对方程作傅立叶变换

  

对方程关于 作傅立叶变换，得到：

$$

\mathcal{F} \left( \frac{\partial^2 u}{\partial t^2} - c^2 \frac{\partial^2 u}{\partial x^2} \right) = 0

$$

利用傅立叶变换的性质：

$$

\frac{\partial^2 \hat{u}(\omega, t)}{\partial t^2} + c^2 \omega^2 \hat{u}(\omega, t) = 0

$$

  

2. 简化为代数方程

  

这个方程是关于 的二阶常微分方程，其解为：

$$

\hat{u}(\omega, t) = A(\omega) \cos(c\omega t) + B(\omega) \sin(c\omega t)

$$

其中 和 由初始条件确定。

  

3. 反变换回时空域

  

通过傅立叶逆变换，将解 转回时空域：

$$

u(x, t) = \mathcal{F}^{-1} \left[ \hat{u}(\omega, t) \right]

$$

  

4. 为什么傅立叶变换有效？

1. 微分变乘法：将微分方程转化为代数方程，简化求解。

2. 线性方程的性质：傅立叶变换与线性运算相容。

3. 处理初始条件和边界条件：在频域中更易结合条件求解。

4. 非周期问题的推广：傅立叶变换是傅立叶级数的推广，适用于非周期问题。

  

5. 总结

  

傅立叶变换将函数从时空域转到频域，把复杂的偏微分方程简化为易解的代数方程，再通过傅立叶逆变换返回原域，从而得到解。

  

这种方法的核心思想是：

将复杂问题转化为简单问题，再还原到原问题的解。

当然可以！以下是直接渲染公式的 Obsidian Markdown 笔记：

  

为什么对函数作傅立叶变换能解数学物理方程？

  

1. 数学物理方程的特征

  

数学物理方程通常是线性偏微分方程，例如：

• 波动方程：

$$

\frac{\partial^2 u}{\partial t^2} - c^2 \nabla^2 u = 0

$$

• 热传导方程：

$$

\frac{\partial u}{\partial t} - \kappa \nabla^2 u = 0

$$

• 拉普拉斯方程：

$$

\nabla^2 u = 0

$$

  

这些方程的特点是包含空间和时间变量的导数项，线性性质使傅立叶变换能够有效简化它们。

  

2. 傅立叶变换的作用

  

傅立叶变换将函数从时空域转化到频域，在频域中，微分运算变成了乘法运算。

  

微分的傅立叶变换性质

  

设 的傅立叶变换为 ，则：

• 一阶导数：

$$

\mathcal{F} \left( \frac{\partial u}{\partial x} \right) = i\omega \hat{u}(\omega, t)

$$

• 二阶导数：

$$

\mathcal{F} \left( \frac{\partial^2 u}{\partial x^2} \right) = -\omega^2 \hat{u}(\omega, t)

$$

  

3. 具体步骤

  

以波动方程为例：

$$

\frac{\partial^2 u}{\partial t^2} - c^2 \frac{\partial^2 u}{\partial x^2} = 0

$$

  

1. 对方程作傅立叶变换

  

对方程关于$x$作傅立叶变换，得到：

$$

\mathcal{F} \left( \frac{\partial^2 u}{\partial t^2} - c^2 \frac{\partial^2 u}{\partial x^2} \right) = 0

$$

利用傅立叶变换的性质：

$$

\frac{\partial^2 \hat{u}(\omega, t)}{\partial t^2} + c^2 \omega^2 \hat{u}(\omega, t) = 0

$$

  

2. 简化为代数方程

  

这个方程是关于$t$的二阶常微分方程，其解为：

$$

\hat{u}(\omega, t) = A(\omega) \cos(c\omega t) + B(\omega) \sin(c\omega t)

$$

其中$A(\omega)$和$B(\omega)$和 由初始条件确定。

  

3. 反变换回时空域

  

通过傅立叶逆变换，将解 转回时空域：

$$

u(x, t) = \mathcal{F}^{-1} \left[ \hat{u}(\omega, t) \right]

$$

  

4. 为什么傅立叶变换有效？

1. 微分变乘法：将微分方程转化为代数方程，简化求解。

2. 线性方程的性质：傅立叶变换与线性运算相容。

3. 处理初始条件和边界条件：在频域中更易结合条件求解。

4. 非周期问题的推广：傅立叶变换是傅立叶级数的推广，适用于非周期问题。

  

5. 总结

  

傅立叶变换将函数从时空域转到频域，把复杂的偏微分方程简化为易解的代数方程，再通过傅立叶逆变换返回原域，从而得到解。

  

这种方法的核心思想是：

将复杂问题转化为简单问题，再还原到原问题的解。

以下是整理好的 拉普拉斯变换在数学物理方程中的应用 的 Markdown 笔记，可以直接在 Obsidian 中渲染：

  

拉普拉斯变换在数学物理方程中的应用

  

1. 拉普拉斯变换的定义

  

对函数 ，其拉普拉斯变换定义为：

$$

F(s) = \mathcal{L}[f(t)] = \int_0^{\infty} f(t) e^{-st} dt, \quad s \in \mathbb{C}

$$

其中$s$是复变变量，且$t>=0$ 。

  

2. 拉普拉斯变换的性质

  

微分运算性质

  

拉普拉斯变换可以将微分方程中的 微分运算 化为 代数运算：

• 一阶导数：

$$

\mathcal{L} \left[ \frac{df(t)}{dt} \right] = sF(s) - f(0)

$$

• 二阶导数：

$$

\mathcal{L} \left[ \frac{d^2f(t)}{dt^2} \right] = s^2 F(s) - sf(0) - f’(0)

$$

  

3. 拉普拉斯变换解偏微分方程的步骤

  

示例：一维热传导方程

  

$$

\frac{\partial u}{\partial t} - \kappa \frac{\partial^2 u}{\partial x^2} = 0, \quad u(x, 0) = f(x)

$$

  

步骤一：对时间变量作拉普拉斯变换

  

对方程关于 作拉普拉斯变换，设 ，则时间导数变换为：

$$

\mathcal{L}\left[ \frac{\partial u}{\partial t} \right] = sU(x, s) - u(x, 0) = sU(x, s) - f(x)

$$

方程变为：

$$

sU(x, s) - f(x) - \kappa \frac{\partial^2 U(x, s)}{\partial x^2} = 0

$$

  

步骤二：化简为常微分方程

  

重新整理方程，得到：

$$

\frac{\partial^2 U(x, s)}{\partial x^2} - \frac{s}{\kappa} U(x, s) = -\frac{f(x)}{\kappa}

$$

这是关于 的二阶常微分方程。

  

步骤三：求解代数方程

  

解出 ，其中 的解形式取决于初始条件和边界条件。

  

步骤四：拉普拉斯逆变换

  

通过拉普拉斯逆变换，将 转回时空域，得到原方程的解 。

  

4. 拉普拉斯变换与傅立叶变换的对比

  

性质 傅立叶变换 拉普拉斯变换

定义域

主要应用 空间域和频率域，解决无界域问题 时间域，解决初值问题

变换核

微分运算 变成 的乘法 变成 的乘法（带初始条件）

适用方程类型 偏微分方程、周期问题 初值问题、瞬态现象

  

5. 总结

• 傅立叶变换：适用于 无界域 和 空间变量，主要解决稳态问题。

• 拉普拉斯变换：适用于 半无界域（如时间域 ），特别适合处理具有初始条件的 瞬态问题。

  

在实际应用中，两者可以结合使用，高效求解数学物理方程。

$$
\left\{
	\begin{aligned}
	&U = \frac{1}{\omega C}I\\
	&\phi_{u} = \phi_{i}-\frac{\pi}{2}
	\end{aligned}
	\right.
$$

# 复数的 \( n \) 次根解法

## 已知条件
复数 \( z \) 表示为：
$$
z = r (\cos \theta + i \sin \theta),
$$
其中：
- \( r \) 为复数的模；
- \( \theta \) 为复数的辐角。

复数的 \( n \) 次根记为 \( w \)，表示为：
$$
w = \rho (\cos \varphi + i \sin \varphi),
$$
其中：
- \( \rho \) 是模；
- \( \varphi \) 是辐角。

---

## 解法过程

### 第一步：根据模和辐角的关系
利用棣莫弗公式：
$$
\rho^n (\cos n\varphi + i \sin n\varphi) = r (\cos \theta + i \sin \theta),
$$
将复数 \( w \) 提到 \( n \) 次方后与 \( z \) 比较。

---

### 第二步：分解模和角度
比较模和角度，得到两个方程：
1. 模的关系：
   $$
   \rho^n = r.
   $$
   即：
   $$
   \rho = r^{\frac{1}{n}}.
   $$
2. 角度的关系：
   $$
   n\varphi = \theta + 2k\pi, \quad k = 0, \pm1, \pm2, \dots.
   $$

---

### 第三步：解得辐角
从角度关系式可以得到：
$$
\varphi = \frac{\theta + 2k\pi}{n}, \quad k = 0, 1, \dots, n-1.
$$

---

## 复数的 \( n \) 次根公式
综合模和角度的结果，复数的 \( n \) 个不同的次根为：
$$
w_k = r^{\frac{1}{n}} \left[ \cos \frac{\theta + 2k\pi}{n} + i \sin \frac{\theta + 2k\pi}{n} \right],
\quad k = 0, 1, \dots, n-1.
$$

其中：
- \( r^{\frac{1}{n}} \) 表示模的 \( n \) 次方根；
- \( \frac{\theta + 2k\pi}{n} \) 表示对应的辐角。

---

## 结果总结
复数的 \( n \) 次根共有 \( n \) 个，分布在复平面上，中心对称，且间隔角度为：
$$
\frac{2\pi}{n}.
$$

你白板底部的那个疑问可以这样回答：**不是那 4 个数随便排列，而是全微分方程组写成矩阵形式时，行对应 \(i_D,i_S\)，列对应 \(v_D,v_S\)，并且链式法则给出 \(a g^T B\) 这个结构化组合。**
---

### 1. 先明确非线性项的两个标量分量

你的非线性电流向量是：
$$
\mathbf{i}_{\text{NL}} = a\,f(v_{GS},v_{DS},v_{BS})
=
\begin{bmatrix}1\\-1\end{bmatrix} f
=
\begin{bmatrix}
+f\\
-f
\end{bmatrix}
$$

所以两个标量分量分别是：
$$
i_{D,\text{NL}} = +f
$$
$$
i_{S,\text{NL}} = -f
$$

其中 $f$ 通过 $v_{GS},v_{DS},v_{BS}$ 间接依赖于 $v_D,v_S$。

---

### 2. 分别写全微分（标量形式）

对 $i_{D,\text{NL}}$：
$$
di_{D,\text{NL}}
=
+\frac{\partial f}{\partial v_D}dv_D
+\frac{\partial f}{\partial v_S}dv_S
$$

对 $i_{S,\text{NL}}$：
$$
di_{S,\text{NL}}
=
-\frac{\partial f}{\partial v_D}dv_D
-\frac{\partial f}{\partial v_S}dv_S
$$

这里最关键的就是源极那行前面必须有**负号**。你白板上两行都写成了正号，这就是漏掉 $a$ 的直接表现。

---

### 3. 先提取公共标量微分，再乘向量 $a$

更紧凑的写法是先算标量 $df$：
$$
df
=
\frac{\partial f}{\partial v_D}dv_D
+
\frac{\partial f}{\partial v_S}dv_S
$$

然后：
$$
d\mathbf{i}_{\text{NL}}
=
a\,df
=
\begin{bmatrix}1\\-1\end{bmatrix}
\left(
\frac{\partial f}{\partial v_D}dv_D
+
\frac{\partial f}{\partial v_S}dv_S
\right)
$$

---

### 4. 写成矩阵乘向量

把括号里的全微分写成行向量乘列向量：
$$
df
=
\begin{bmatrix}
\dfrac{\partial f}{\partial v_D} & \dfrac{\partial f}{\partial v_S}
\end{bmatrix}
\begin{bmatrix}dv_D\\dv_S\end{bmatrix}
$$

于是：
$$
d\mathbf{i}_{\text{NL}}
=
\underbrace{
\begin{bmatrix}1\\-1\end{bmatrix}
\begin{bmatrix}
\dfrac{\partial f}{\partial v_D} & \dfrac{\partial f}{\partial v_S}
\end{bmatrix}
}_{a \cdot (\partial f/\partial \mathbf{v})}
\begin{bmatrix}dv_D\\dv_S\end{bmatrix}
$$

乘开就是正确的 $2\times 2$ 雅可比矩阵：
$$
\begin{bmatrix}
di_{D,\text{NL}}\\
di_{S,\text{NL}}
\end{bmatrix}
=
\begin{bmatrix}
\dfrac{\partial f}{\partial v_D} &
\dfrac{\partial f}{\partial v_S}\$$6pt]
-\dfrac{\partial f}{\partial v_D} &
-\dfrac{\partial f}{\partial v_S}
\end{bmatrix}
\begin{bmatrix}
dv_D\\
dv_S
\end{bmatrix}
$$

对照你白板上的错误版本：第二行应该是第一行的相反数，而不是照抄。

---

### 5. 代入链式法则结果（回到 $g_m,g_{ds},g_{mb}$ 和 $B$）

你前面已经算出：
$$
\frac{\partial f}{\partial v_D}
=
g_m\cdot 0 + g_{ds}\cdot 1 + g_{mb}\cdot 0
=
g_{ds}
$$

$$
\frac{\partial f}{\partial v_S}
=
g_m(-1)+g_{ds}(-1)+g_{mb}(-1)
=
-(g_m+g_{ds}+g_{mb})
$$

代进上面矩阵：
$$
\frac{\partial \mathbf{i}_{\text{NL}}}{\partial \mathbf{v}}
=
\begin{bmatrix}
g_{ds} & -(g_m+g_{ds}+g_{mb})\\
-g_{ds} & +(g_m+g_{ds}+g_{mb})
\end{bmatrix}
$$

这正是你前面手稿里非线性部分的雅可比矩阵。

---

### 6. 为什么必须出现 $a$？

因为雅可比矩阵的定义是：
$$
\left(\frac{\partial \mathbf{i}}{\partial \mathbf{v}}\right)_{ij}
=
\frac{\partial i_i}{\partial v_j}
$$

- 第 1 行是 $i_D$，它对 $f$ 的系数是 $+1$；
- 第 2 行是 $i_S$，它对 $f$ 的系数是 $-1$。

所以两行天然差一个负号。这个行方向的符号因子就是向量 $a$。漏掉 $a$，两行就会变得一模一样，就和你白板上写的一样了。

一句话总结：
$$
d\mathbf{i}_{\text{NL}}
=
a
\begin{bmatrix}
\dfrac{\partial f}{\partial v_D} & \dfrac{\partial f}{\partial v_S}
\end{bmatrix}
\begin{bmatrix}dv_D\\dv_S\end{bmatrix}
=
\begin{bmatrix}
g_{ds} & -(g_m+g_{ds}+g_{mb})\\
-g_{ds} & g_m+g_{ds}+g_{mb}
\end{bmatrix}
\begin{bmatrix}dv_D\\dv_S\end{bmatrix}
$$
这样非线性项的矩阵化就完全正确了。