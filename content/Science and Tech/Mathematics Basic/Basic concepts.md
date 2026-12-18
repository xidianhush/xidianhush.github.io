
Abstract, abstract, abstract! 
Describe it in human language! 
Describe it in human language! 
Describe it in human language!

# Some basic concepts

$$
\begin{array}{lllllllll}
\hline
\text{概念}
& \text{形式}
& \text{输入可以是什么}
& \text{输出可以是什么}
& \text{定义域/陪域}
& \text{核心限制}
& \text{是否狭义变换}
& \text{主要分支}
& \text{Example} \\
\hline
\text{映射 / 函数}
& f:X\to Y
& \text{任意集合元素：数、点、向量、函数等}
& \text{任意集合元素}
& X\to Y
& \text{每个 }x\text{ 唯一对应一个 }y
& \text{否，除 }X=Y
& \text{全数学}
& \text{ }y=x^2,\;A\mapsto |A|(\text{集合基数}) \\
\text{狭义变换}
& T:X\to X
& X\text{ 的元素}
& X\text{ 的元素}
& X\to X
& \text{定义域 = 陪域；不要求线性、连续、可逆}
& \text{是}
& \text{几何、拓扑、线性代数}
& \mathbb R^2\text{ 平面旋转，置换} \\
\text{广义变换 / transform}
& T:X\to Y
& \text{函数、向量、状态等}
& \text{函数、向量、状态等}
& \text{可不同}
& \text{非严格术语；常等于算子/积分变换}
& \text{不一定}
& \text{分析、泛函分析、物理数学}
& \text{Fourier 变换} \\
\text{线性映射}
& T:V\to W
& \text{向量空间 }V\text{ 的向量}
& \text{向量空间 }W\text{ 的向量}
& V\to W
& \text{保持加法与数乘；同一标量域}
& \text{若 }V=W\text{ 则是}
& \text{线性代数、泛函分析}
& \mathbb R^3\to\mathbb R^2 \text{投影} \\
\text{线性变换}
& T:V\to V
& V\text{ 的向量}
& V\text{ 的向量}
& V\to V
& \text{线性 + 同空间}
& \text{是}
& \text{线性代数、泛函分析}
& \text{矩阵乘法 }A\boldsymbol x \\
\text{算子}
& T:X\to Y
& \text{函数、向量、序列}
& \text{函数、向量、序列}
& \text{常为函数空间/向量空间之间}
& \text{可线性/非线性，可有界/无界}
& \text{若 }X=Y\text{ 可称}
& \text{泛函分析、算子理论}
& \text{微分算子 }\frac{d}{dx} \\
\text{泛函}
& J:X\to K
& \text{函数、向量、序列}
& \text{标量：实数或复数}
& \text{函数空间/向量空间 }\to\text{ 标量域}
& \text{输出必须是标量}
& \text{通常不是}
& \text{泛函分析、变分法}
& J[f]=\int_0^1 f(x)\,dx \\
\text{线性泛函}
& J:V\to K
& \text{向量、函数}
& \text{标量}
& \text{向量空间 }\to\text{ 标量域}
& \text{线性 + 输出标量}
& \text{通常不是}
& \text{线性代数、泛函分析}
& \mathbb R^n \text{点积 } \boldsymbol v\mapsto \boldsymbol a^\mathsf T \boldsymbol v \\
\text{可测函数}
& f:(X,\Sigma,\mu)\to \mathbb R
& \text{测度空间中的点}
& \text{实数或复数}
& \text{测度空间 }\to\text{ 数域}
& \text{必须可测}
& \text{一般不是}
& \text{实变函数}
& \text{指示函数 }\chi_A(x) \\
\text{连续映射}
& f:X\to Y
& \text{拓扑空间中的点}
& \text{拓扑空间中的点}
& \text{拓扑空间之间}
& \text{连续}
& \text{若 }X=Y\text{ 且为自同胚可算}
& \text{拓扑学}
& \mathbb R\to\mathbb R,\; f(x)=x^3 \\
\hline
\end{array}
$$

# Functions or Map

Single number can be in put a output
Saber vector can be in

# Some mathematical methodologies
## abstraction

> 抽象是“忽略差异、保留共同结构”的过程


多个具象化的东西->归纳->抽象的概念