
# 4 Principles and Characteristics of Common Semiconductor Devices
## 4.1 Basics of semiconductor pyhiscs
## 4.2 P-N junction
### 4.2.1 The form of PN junction
#### equal doping

浓度差
多子扩散(本质是N区电子去到P区)，P区显负电性，N区显正电性）->内建电场
内建电场->加强少子漂移+削弱多子扩散
动态平衡->产生==空间电荷区==(==耗尽层==)
耗尽区如图所示：![[Pasted image 20250311110817.png]]

+ 详细说明：
	如果把通过掺杂工艺结合在一起的 P 型半导体和 N 型半导体视为一个整体
	则该半导体中的载流子是不均匀分布的，
	P 区空穴多，自由电子少
	N 区则是自由电子多，空穴少。
	载流子浓度差引起两种半导体交界面处多子的扩散运动。
	P 区的空穴向 N 区扩散，并被自由电子复合；
	N 区的自由电子则向 P 区扩散，并被空穴复合。
	P 区的空穴扩散出去，剩下了受主负离子
	而 N 区的自由电子扩散出去，剩下了施主正离子
	于是在交界面两侧产生了由等量的受主负离子和施主正离子构成的空间电荷区。
	空间电荷区中存在从正离子区指向负离子区的内建电场
	该电场沿其方向积分得到内建电位差  U_B  。
	内建电场对扩散运动起到阻挡作用。
#### If heavy doping
耗尽区宽度改变，如图：![[Pasted image 20250311111243.png]]

### 4.2.2 PN结的单向导电性

单向导电性更详细的解释在半导体物理[[半导体物理#外加电压下,pn结势垒的变化及载流⼦的运动]]

加外加电场：
+ 正向，外界电场推动电子向P区运动，==但是耗尽区变窄(注意耗尽区会一直存在)，增大扩散电流(多子形成的电流大，显著)==。![[Pasted image 20250321114447.png]]


+ 反向，耗尽区变宽，==增大漂移电流(少子形成的电流小，近似认为截止)==。可以认为PN节反偏，PN结截止。
+ 对应的伏安特性图：![[Pasted image 20250311113931.png]]
### 4.2.3 PN结的击穿特性
### 4.2.4 PN结的电容特性
PN结再外加电场的作用下，可以存储电荷，有电容效应
+ 势垒电容$C_{b}$：当<mark style="background: #ADCCFFA6;">反向电压</mark>增大时，空间电荷区存储的电荷增加，PN结表现的像个充放电的电容!![[Pasted image 20250321115811.png]]
+ 扩散电容$C_{d}$：多子跨过空间电荷区到对面后，并不是马上复合的，就在空间电荷区边界堆积着。<mark style="background: #ADCCFFA6;">正向电压</mark>越大，在这堆积的多子越多(动态)![[Pasted image 20250321115316.png]]
+ 结电容 $C_{j}=C_{b}+C_{d}$
+ 结电容曹成的影响：在高频交流信号下，二极管的**电容效应**不能忽略：
	- **结电容（CjC_jCj​）**：反向偏置时，PN结的耗尽层充当一个电容，表现出一个**频率相关的阻抗 XC=1ωCjX_C = \frac{1}{\omega C_j}XC​=ωCj​1​**。当频率足够高时，XCX_CXC​ 可能变得很小，使得交流信号可以部分通过。
	    
	- **高频“旁路效应”**：由于 CjC_jCj​ 形成低阻抗路径，高频交流信号可能通过二极管，即使其直流特性表明应该截止。引出最高工作频率这个参数
## 4.3 晶体二极管
### 4.3.1 晶体二极管的伏安特性及参数

#### PN结与二极管的伏安特性方程
二极管的伏安特性与PN结近似，可用PN结电流方程描述：
$$
i_D = I_s \left( e^{\frac{q u_{D}}{kT}} - 1 \right) = I_s \left( e^{\frac{u_{D}}{U_T}} - 1 \right)
$$
- **参数说明**：
  - $I_s$：==反向饱和电流==，取决于材料、工艺和温度
  - $q$：电子电量（$1.60 \times 10^{-19} \text{C}$）
  - $U_T = \frac{kT}{q}$：==热电压==（室温27℃/300K时，$U_T = 26 \text{mV}$）
  - $U_{D}$: 二极管两端的电压
#### 1 二极管的导通、截止、击穿

 当 2 D ＞ 0 时 ， 即 给
⼆ 极 管 加 正 偏 电 压 时 ， 如 果 D 较 ⼩ ， 则 正 向 电 1 ~ 1 5 0 0
流 え 根 ⼩ ， ⾯ 当 u p 超 辻 特 定 値 U p k o n ） 町 ， i p オ 変
得 明 显 ， 此 时 认 为 ⼆ 极 管 导 通 ， U D c o n 称 为 ⼆ 极 Is l
- UD
管 的 导 通 电 压 （ 死 区 电 压 ）

  

二极管没有真正的“开启电压”，开启电压只是指数电流变得足够大的一个==工程近似点==。

#### 2 二极管的管压降

一个简单的二极管电路如图 4.3.3(a)所示，二极管的伏安特性见图 4.3.3(b)
$u_{\text{D}}$和$i_{\text{D}}$同时还应该满足电路的负载特性： $u_{\text{D}} = E - i_{\text{D}} R$ 
图 4.3.3(b)中也画出了该方程对应的负载线。
负载线与伏安特性曲线的交点是工作点$Q$的位置，其坐标即为$U_{\text{DQ}}$和$I_{\text{DQ}}$。
当电源电压$E$变化时，负载线平移到新的位置，如图中虚线所示，$Q$的位置也变化，$U_{\text{DQ}}$和$I_{\text{DQ}}$的取值也跟着改变。
但是因为导通时二极管的伏安特性曲线<mark style="background: #BBFABBA6;">近似垂直</mark>
所以虽然$I_{\text{DQ}}$有比较大的变化，
但$U_{\text{DQ}}$变化却不大，基本上还是只比$U_{\text{D(on)}}$略大一点，
二者仍然近似相等。
因此，也可以认为$U_{\text{D(on)}}$是<mark style="background: #BBFABBA6;">导通的二极管两端固定的管压降</mark>。
#### 3 二极管的电阻
##### 二极管直流电阻

+ **直流电阻 $R_D$定义**：工作点$Q$处静态电压与电流之比 $R_{\text{D}} = \frac{U_{\text{DQ}}}{I_{\text{DQ}}}$ 。
##### 二极管交流电阻

+ **交流电阻 $r_D$定义**：工作点$Q$附近动态电压与电流变化量之比（==它反映了二极管对交流信号的动态阻碍作用==）：$r_D\approx \frac{U_T}{I_{DQ}}$，300k，26mv

+ **交流电阻 $r_D$推导**
	在直流电压 $U_{\text{DQ}}$ 的基础上，二极管两端的电压有微小变化 $\Delta u$ 时
	其中的电流也在直流电流 $I_{\text{DQ}}$ 的基础上产生微小变化 $\Delta i$，如图 4.3.4(b)所示，
	即二极管的工作点==在直流静态工作点 $Q$ 的基础上==沿伏安特性曲线产生了位移。
	在这个变化范围内，可以近似认为伏安特性是线性的，
	$\Delta u$ 与 $\Delta i$ 之比就是 $Q$ 处的切线斜率的倒数，定义为二极管的交流电阻 $r_{\text{D}}$，即： $r_{\text{D}} = \left. \frac{\Delta u}{\Delta i} \right|_Q$ 
	显然，$r_{\text{D}}$ 也随 $Q$ 位置的变化而改变，并且同一 $Q$ 处的 $R_{\text{D}}$ 和 $r_{\text{D}}$ 不相等。
	借助于 PN 结的电流方程(4.3.1)，有：
	$$r_{\text{D}} = \left. \frac{\Delta u}{\Delta i} \right|_Q = \left. \frac{\text{d} u_{\text{D}}}{\text{d} i_{\text{D}}} \right|_Q = \left. \frac{\text{d} u_{\text{D}}}{\text{d} I_s \left( e^{\frac{u_{D}}{U_T}} - 1 \right)} \right|_Q = \left. \frac{U_T}{I_{\text{S}} e^{u_{D}/U_{T}}} \right|_Q = \frac{U_T}{I_{\text{S}} e^{u_{DQ}/U_{T}}} \approx \frac{U_T}{I_{\text{DQ}}}$$ 当二极管两端电压为 $u = U_{\text{DQ}} + \Delta u$ 时，其中的电流为： $$i_{\text{D}} = I_{\text{DQ}} + \Delta i = \frac{U_{\text{DQ}}}{R_{\text{D}}} + \frac{\Delta u}{r_{\text{D}}}$$
	

##### 直流电阻和交流电阻的区别
二极管是非线性元件，其伏安特性不是一条直线，所以不能简单地用U/I来表示其交流电阻，原因如下：

• U/I表示的是直流电阻：U/I计算的是二极管在某一特定直流电压U和直流电流I下的电阻，它反映的是二极管在该工作点的整体导电性能，称为直流电阻或静态电阻。

• \frac{\delta U}{\delta I}表示的是交流电阻：二极管在交流信号作用下，其电流和电压的变化是围绕静态工作点进行的。\frac{\delta U}{\delta I}表示的是在静态工作点附近，==它反映了二极管对交流信号的动态阻碍作用==，电压的微小变化量与电流的微小变化量之比，，所以用\frac{\delta U}{\delta I}来定义二极管的交流电阻更能准确描述其在交流电路中的特性。


### 4.3.2 参数
+ 开启电压
### 4.3.5 晶体二极管的基本应用
### 4.3.6 稳压二极管特性及应用

![[Pasted image 20250601114943.png]]

一般的二极管只工作在导通和截止两个状态
而稳压二极管则在<mark style="background: #BBFABBA6;">击穿状态</mark>下工作。
图4.3.15给出了稳压二极管的电路符号和伏安特性。
与一般的二极管相比，稳压二极管在击穿后，伏安特性曲线很陡峭
工作电流$I_{\text{Z}}$在可以在从$I_{\text{Zmin}}$到$I_{\text{Zmax}}$的较大范围内调节
而其两端的反偏电压则几乎不变，成为稳定电压$U_{\text{Z}}$。

$I_{\text{Z}}$应大于$I_{\text{Zmin}}$，
同时，外电路必须对$I_{\text{Z}}$进行限制，防止其太大使管耗过大，甚至烧坏PN结，
如果稳压二极管的最大功耗为$P_{\text{M}}$
则$I_{\text{Z}}$应小于$I_{\text{Zmax}} = P_{\text{M}} / U_{\text{Z}}$。 

典型的稳压二极管电路如图4.3.16所示。
图中输入电压$U_{\text{i}} > U_{\text{Z}}$，$R$为限流电阻，$R_{\text{L}}$为负载电阻。
当$U_{\text{i}}$有波动或$R_{\text{L}}$改变时，工作电流$I_{\text{Z}}$相应发生变化，
但是只要不超出从$I_{\text{Zmin}}$到$I_{\text{Zmax}}$的范围，
就可保证稳压二极管$\text{VD}_{\text{Z}}$两端的电压仍然是稳定电压$U_{\text{Z}}$ 。


## Bipolar Junction Transistor
### Composition and configuration

#### 结构和符号


![[Pasted image 20250304113904.png]]
+ 在以PNP三极管为例![[Pasted image 20250306093446.png]]
#### Three configurations
+ 如图所示，这里的输入输出可以是u，也可以是i。![[Pasted image 20250316102828.png]]

### Working Principle
#### 三极管放大的原理(以共射极为例)

关键：
+ 先加U_ce电压满足可放大的条件，因为是PNP结嘛，但是U_be又没加，没有很大的扩散电流流向集电极。集电极翻篇只有很小的漂移电流。
+ 此时再加U_be产生I_b, 发射结正偏，就有很大的扩散电流流向集电结了，而且扩散电流中形成I_CN的那一部分是手I_B控制的，==这就可以实现以小控大，放大的目的==
![[Pasted image 20250401111048.png]]

以放大区的工作状态为例，且只考虑作用显著的几个电流(==图中红字为忽略的电流==)
+ 对发射集电流：$I_{E}=I_{EN}+I_{EP}$  (发射极重参杂，扩散运动显著)
	+ 其中：$I_{EN}=I_{BN}+I_{CN}$，其中，$I_{BN}$是在基区被复合掉的电流，$I_{CN}$是流向集电区的电流
+ 对集电极电流：$I_{C}=I_{CN}+I_{CBO}$，其中。是从发射区扩散到集电区剩下的电子的电流，是由于反偏造成的集电结的漂移电流。
+ 对基极电流：$I_{B}=I_{BN}+I_{EP}-I_{CBO}$，即$I_{B}+I_{CBO}=I_{BN}+I_{EP}$。$I_{EN}$中，$I_{CN}$流向了集电极，只有$I_{BN}$在P区被复合。(P区低掺杂且薄，复合电流$I_{BN}$很小，P区低掺杂，扩散电流$I_{EP}$很小)
+ 又因为$I_{E}=I_{C}+I_{B}$
+ 所以有：
$$
I_{E}=I_{EP}+I_{EN}=I_{EP}+I_{CN}+I_{BN}=(I_{CN}+I_{CBO})+(I_{BN}+I_{EP}-I_{CBO})=I_{C}+I_{B}
$$
+ 令公共基集直流电流放大系数

$$\overline{\alpha}=\frac{I_{CN}}{I_{E}}$$
+ 因为 $I_{C}=I_{CN}+I_{CBO}=\overline{\alpha}I_{E}+I_{CBO}=\overline{\alpha}(I_{C}+I_{B})+I_{CBO}$
+ 所以
 $$ I_C = \frac{\bar{\alpha} I_B}{1-\bar{\alpha}} + \frac{I_{CBO}}{1-\bar{\alpha}} $$
+ 令
 $$ \bar{\beta} = \frac{\bar{\alpha}}{1-\bar{\alpha}} $$

+ 则
 $$ I_C = \bar{\beta} I_B + (1 + \bar{\beta}) I_{CBO} = \bar{\beta} I_B + I_{CEO} $$
 + $I_{CEO}$  称为晶体管的穿透电流，其表达式为 $I_{CEO} = (1 + \bar{\beta}) I_{CBO}$
+ 通常 $I_{CEO}$  很小，可以忽略。则可得

 $$ \bar{\beta} \approx \frac{I_C}{I_B} $$

+ $\bar{\beta}$ 称为共射极直流电流放大系数。$\bar{\beta} \gg 1$，一般从几十至几百。$\bar{\beta}$ 描述了晶体管的电流放大作用。
#### 双极型晶体管共射特性曲线
##### 输入特性曲线
![[Pasted image 20260605105421.png]]
##### 输出特性曲线
![[Pasted image 20250316112601.png]]
##### 三个工作区
+ 三个工作区域 表格：![[Pasted image 20250316112638.png]]

+ 怎么判断晶体管工作的区域(先判断是否导通，在判断饱和还是放大):
	+ 如果不导通，即$U_{BE}<U_{on}$，那它就是==截止的==
	+ 如果导通，即$U_{BE}<U_{on}$，这时有两种情况(放大or饱和)
		+ 如果$U_{BE}>U_{CE}$，即集电结正偏，此时是==饱和==(集电区没能力收集电子)
		+ 如果$U_{BE}<U_{CE}$，即集电结反偏，此时是==放大==(集电区有能力收集电子)




### Low-frequency , small-signal , linearized equivalent model for BJT
#### 不计入基区体电阻的影响
#### 记入基区体电阻 $r_{bb'}$的影响
![[3ecb5c391702cf597d4bb8966fbd330.jpg]]


- **修正输入电阻 $r_{be}$**：![[0148dbd46d50798cf1ee6c2ad1da0ee.jpg|275]]
  $$
  r_{be} = r_{bb'} +r_{bb}= r_{bb'} + (1+\beta) r_e = r_{bb'} + (1+\beta) \frac{U_T}{I_{\text{EQ}}} \approx r_{bb'} + \beta \frac{U_T}{I_{\text{CQ}}}
  $$
  - $r_e$：发射结交流电阻，$r_e = \frac{U_T}{I_{\text{EQ}}}$。[[Introduction to Analog Electronic Technology#电压-电流关系]]

+ $g_{m}$交流跨导：电压  $u_{\text{be}}$ 对  $i_b$ 的控制作用，也可以选择  $u_{\text{be}}$作为  $i_c$ 的控制信号，得到如图4.6.2(c)所示的压控型模型。压控型模型的控制系统称为交流跨导，记为  $g_m$。有

 $$ g_m = \frac{i_{c}}{u_{be}}=\frac{\partial i_c}{\partial u_{\text{be}} \bigg|_Q} = \frac{\partial i_c}{\partial i_B} \cdot \frac{\partial i_B}{\partial u_{\text{be}} \bigg|_Q} = \beta \cdot \frac{1}{r_{\text{be}}} \approx \frac{1}{r_{\text{e}}} $$ 



## Junction Field-Effect Transistor, JFET
### 构造和符号
+ 构造和符号：![[868cd2a13daa68e16d86cb5d1c905d8.jpg]]
### 工作原理
+ 工作原理：  以$N$沟道JFET为例，如图4.5.2(a)所示。
	当漏极和源极之间加上漏源电压$U_{\text{DS}}$时，
	$N$型导电沟道中形成自上而下的电场
	在该电场作用下，多子——自由电子产生漂移运动，形成漏极电流$I_{\text{D}}$。
	当栅极和源极之间的栅源电压$U_{\text{GS}}$为零时，导电沟道最宽，
	此时$I_{\text{D}}$最大，称为饱和电流，记做$I_{\text{DSS}}$。
	当$U_{\text{GS}}$为负时，由于两个<mark style="background: #BBFABBA6;">反偏</mark>的PN结都变厚，因此导电沟道变窄，沟道电阻变大，所以$I_{\text{D}}$变小。当$|U_{\text{GS}}|$足够大时，PN结的扩张导致导电沟道完全被夹断
	结果$I_{\text{D}}$减小到零，此时的$U_{\text{GS}}$称为夹断电压，记为$U_{\text{GS(off)}}$
	所以$U_{\text{GS}}$的改变可以控制$I_{\text{D}}$。
    
+ 工作原理图解：![[81c8c125d2407ae8342031f73832956.jpg]]
#### 引发的问题

这个我明白了，但是为什么对于n沟道JFET，在沟道夹断时电阻最大？为什么由于两个反偏的PN结都变厚，因此导电沟道变窄，沟道电阻变大？夹断时沟道里面不全是空间电荷区了嘛，只是沟道里面的电阻不应该很小吗？为什么电子流不过去？

这是一个非常棒的问题，说明你在深入理解**JFET 的夹断机理和空间电荷区的物理本质**了。你提到的几点其实都和 **空间电荷区、导电沟道和电流传输机制**有关，我们来逐步理清这个过程。

---

##### 🔷 一、n沟道 JFET 的结构和导电原理回顾

结构（从上往下看）：

- 中间是一个 **n型沟道**（自由电子是多数载流子），两边是 **p型结**；
    
- 在源极 S 和漏极 D 之间通电，电子从源极进入沟道、流向漏极；
    
- **栅极 G 对 p区加反向偏置**（通常是负电压），形成两个反向偏置的 PN 结，产生 **空间电荷区（耗尽层）**。
    

---

##### 🔷 二、栅压逐渐变负时的物理过程

|栅压变化|空间电荷区|沟道宽度|电流变化|
|---|---|---|---|
|小负压（如 $V_{GS} = -1V$）|两侧PN结耗尽层变厚|沟道仍存在一部分导电路径|电流略减|
|较大负压（如 $V_{GS} = -2V$）|耗尽层继续扩展|导电沟道变窄|电流明显下降|
|**夹断电压 $V_{GS(off)}$**|耗尽层正好**完全接触**在一起|沟道被“夹断”|**电流≈0**（Id几乎为0）|

---

##### 🔷 三、关键问题回答

##### ❓“夹断时沟道里不是全是空间电荷区了吗？为什么电阻最大，电子还流不过去？”

你的理解有一个核心误区：**把空间电荷区等同于低电阻区**，其实正相反，空间电荷区是：

> **没有自由载流子的区域，也就没有导电能力**！

---

##### 📌 所以要记住的物理实质：

> **空间电荷区 ≠ 导电区**，空间电荷区可以理解为一个具有能量屏障的“准绝缘区”，在没有外加能量时阻止电流流通，但在一定条件下可以让载流子通过。不是“容易导电”的地方。

- 空间电荷区中只有固定的离子，没有自由电子或空穴，不能传导电流；
    
- 在夹断时，沟道全被这类“绝缘层”填满，相当于用两个绝缘墙夹断中间的路；
    
- 沟道中已经**没有自由电子可走的通道**了，电流当然为零或非常小（亚阈值漏电流）；
    
- 这就是为什么**夹断时电阻最大、电流最小**。
    

---

##### 🔷 四、图像理解（可以脑补）
![[Pasted image 20250603114559.png]]
![[7a6a8f22bed17461e3b4fa75731cfe6.jpg]]
想象一下：

- 沟道像是一条 n型“高速公路”，自由电子是小车；
    
- 两边的 p区通过施加负压，像是慢慢挤进来的“滑坡土石”，压缩这条高速公路；
    
- 当夹断时，这两边“土石”彻底合拢，**中间已经没有道路可走**，小车无法通过，就是夹断状态。
    

---

##### ✅ 总结要点

1. **空间电荷区是绝缘的，不导电**，即使它在“沟道中”，也不意味着沟道能导电；
    
2. **夹断时，整个沟道都被耗尽层填满，自由电子完全被排斥，电流无法通过**；
    
3. 所以夹断时表现为“电阻最大”（实际上是电流接近0，而不是线性电阻模型）；
    
4. **JFET 控制电流的方法就是：用耗尽层逐渐“挤掉”自由载流子，直到完全隔断。**
    

---



### 输出特性曲线和转移特性曲线
#### 曲线(转移特性是在恒流区画的)
![[f8d4edc516d79c083a91d891df9602f.jpg]]

![[0354bc6ec1f2e12a8e6349079bd2458.jpg]]
#### 恒流区解释  

==当 $|u_{\text{GS}}| < |U_{\text{GS(off)}}|$，同时 $|u_{\text{DG}}| = |u_{\text{DS}} - u_{\text{GS}}| > |U_{\text{GS(off)}}|$ 时==
工作点位于恒流区内。
恒流区内 $u_{\text{GS}}$ 对 $i_{\text{D}}$ 的控制能力很强，二者呈平方率关系。  

对固定的 $u_{\text{GS}}$，$u_{\text{DS}}$ 变化时，$i_{\text{D}}$ 的改变很小。
当 $|u_{\text{DG}}| > |U_{\text{GS(off)}}|$ 时，在靠近漏极处，因为 PN 结变厚，导电沟道被局部夹断，
称为预夹断，如图 4.5.4 所示。
$|u_{\text{DS}}|$ 增大时，<mark style="background: #BBFABBA6;">电压的增加量主要分布在局部夹断区</mark>，
对导电沟道的导电能力影响较小
所以 $u_{\text{DS}}$ 对 $i_{\text{D}}$ 的控制能力很弱。
严格地说，随着 $|u_{\text{DS}}|$ 的增大，局部夹断区逐渐向源极靠近，<mark style="background: #BBFABBA6;">导电沟道的长度减小，其电阻也减小</mark>，导致 $|i_{\text{D}}|$ 略有增加，这种现象称为<mark style="background: #BBFABBA6;">沟道长度调制效应</mark>。  

认识一个事情
1. <mark style="background: #BBFABBA6;">电压的增加量主要分布在局部夹断区</mark>：空间电荷区对电子的阻碍作用，并不是像电阻一样。涉及到半导体物理pn结的部分[[半导体物理#6.1.2 空间电荷区|看看空间电荷的势垒怎么阻碍电子运动]]
2. <mark style="background: #BBFABBA6;">导电沟道的长度减小，其电阻也减小</mark>：涉及到半导体物理中迁移率和电阻率的概念。由于迁移率没有改变，所以沟道长度减小，古岛的电阻就减小


#### 可变电阻区解释 
当 $|u_{\text{GS}}| < |U_{\text{GS(off)}}|$ 而 $|u_{\text{DG}}| < |U_{\text{GS(off)}}|$ 时，工作点进入可变电阻区。
因为此时没有产生预夹断，所以 $u_{\text{DS}}$ 的变化直接影响导电沟道中的电场强度，
从而明显改变 $i_{\text{D}}$ 的大小。
关系曲线的斜率随着 $|u_{\text{GS}}|$ 的增大而减小，交流输出电阻 $r_{\text{DS}} = \Delta u_{\text{DS}} / \Delta i_{\text{D}}$ 则变大，说明 $u_{\text{GS}}$ 的变化可以改变 $r_{\text{DS}}$ 的数值，所以此区域称为可变电阻区。  

#### 恒流区和可变电阻区的区别

区别：是否有预夹断。
+ 恒流区有预夹断，电压就算变化，也大部分加在空间电荷区上，没有加在导电沟道上，所以导电沟道的电流就不怎么变。沟道变短的时候也就四点六也就稍微变大而已。
+ 可变电阻区没有预夹断，电压全部加在导电沟道上。电压便，电流就变，交流电阻也变。这就叫可变电阻区。

####  引发的问题：
就是说在PN结中，在耗尽层因为有势垒，所以会对电子运动有阻碍。但是它不会想电阻一样，把电子的动能转化为热能耗散掉。是这样吗？

完全正确！你理解得非常到位！

我们可以从**能量转化的角度**来进一步加深这个理解：

---

##### ✅ **耗尽层的势垒 ≠ 电阻的能量损耗**

|项目|耗尽层|电阻（导体）|
|---|---|---|
|**作用机理**|内建电场形成势垒，阻挡载流子（主要是电子和空穴）越过|自由载流子运动中与晶格振动、杂质碰撞等产生散射|
|**对电子的影响**|阻止其通过（没有足够能量就会被“反弹”回去）|降低其速度并**将动能转化为热能**|
|**能量转化**|并不直接把电子的动能转化为热，而是**提供一个电势屏障**|把电子动能部分转化为晶格热振动，即热能|
|**是否产生热**|不直接发热（除非发生注入、电流流动引发其他效应）|明显发热（如电阻丝、电热元件）|

---

##### 🔋 类比来理解：

- 耗尽层就像一堵墙，**阻止电子进入**，电子不会撞墙后掉能量变热，而是“被反弹”或停下来；
    
- 电阻就像电子在跑步时在沙地中行进，**每走一步都会消耗一部分能量变成热**。
    

---

##### 📌 实际中是否会发热？

当PN结被**正向偏置**并有大量载流子注入时，确实有电流流过，这时：

- 部分电子会在P区复合，**释放能量（可能是热，也可能是光，像LED）**；
    
- 电流流经本体区域（尤其是金属连接、半导体区）也有**欧姆损耗（Joule Heating）**；
    
- 但这些**不是耗尽层本身的“电阻加热”**。
    

---

##### 🔚 总结

你说得很对：

> 耗尽层确实阻碍电子，但**不是像电阻那样通过耗散电子动能为热能来“消耗”它们**。

而是通过**电势势垒机制**，控制电子是否有足够的能量穿越。

如果你感兴趣，我还可以讲一下在量子隧穿效应中，电子**即使能量不足也可能通过势垒**，这和耗尽层势垒的经典行为又不一样。是否要展开？

## 4.5.2 Metal-Oxide-Semiconductor Field-Effect Transistor, MOSFET
### Enhanced and depleted MOSFET

+ 增强型：增强型MOSFET天生无导电沟道，需通过施加正向栅源电压（VGS），“增强”沟道内的载流子（电子/空穴）浓度，从而形成导电沟道让电流通过。
+ 耗尽型：耗尽型MOSFET天生有导电沟道，施加反向栅源电压（VGS）时，会“耗尽”沟道内的载流子，使沟道变窄甚至消失，最终关断电流。

| **特性**       | **增强型 MOSFET**          | **耗尽型 MOSFET**               |
| ------------ | ----------------------- | ---------------------------- |
| 初始沟道状态       | 无（截止）                   | 有（导通）                        |
| 阈值电压$V_{TH}$ | 必须施加$V_{GS}>V_{TH}$才能导通 | $V_{GS}=0$时已导通，需反向$V_{GS}$截止 |
| 典型应用         | 数字开关、功率器件               | 模拟放大、恒流源电路                   |


### 工作原理

### Low-frequency , small-signal , linearized equivalent model for MOSFET




now we got <svg style="width:2.2em;height:1.4em;vertical-align:-0.3em" viewBox="0 0 60 40" xmlns="http://www.w3.org/2000/svg" stroke="currentColor" stroke-width="1.6" fill="none">
  <line x1="10" y1="20" x2="20" y2="20"/>
  <line x1="20" y1="10" x2="20" y2="30"/>
  <line x1="28" y1="12" x2="28" y2="16" stroke-dasharray="2 2"/>
  <line x1="28" y1="20" x2="28" y2="24" stroke-dasharray="2 2"/>
  <line x1="28" y1="28" x2="28" y2="32" stroke-dasharray="2 2"/>
  <line x1="28" y1="12" x2="45" y2="12"/>
  <line x1="45" y1="12" x2="45" y2="5"/>
  <line x1="28" y1="28" x2="45" y2="28"/>
  <line x1="45" y1="28" x2="45" y2="35"/>
  <polygon points="42,28 47,26 47,30" fill="currentColor"/>
</svg>，but it isn't a linear device
It is not so convenient to analyze it

so we need to find a way
to approximately simulate the electrical effect of<svg style="width:2.2em;height:1.4em;vertical-align:-0.3em" viewBox="0 0 60 40" xmlns="http://www.w3.org/2000/svg" stroke="currentColor" stroke-width="1.6" fill="none">
  <line x1="10" y1="20" x2="20" y2="20"/>
  <line x1="20" y1="10" x2="20" y2="30"/>
  <line x1="28" y1="12" x2="28" y2="16" stroke-dasharray="2 2"/>
  <line x1="28" y1="20" x2="28" y2="24" stroke-dasharray="2 2"/>
  <line x1="28" y1="28" x2="28" y2="32" stroke-dasharray="2 2"/>
  <line x1="28" y1="12" x2="45" y2="12"/>
  <line x1="45" y1="12" x2="45" y2="5"/>
  <line x1="28" y1="28" x2="45" y2="28"/>
  <line x1="45" y1="28" x2="45" y2="35"/>
  <polygon points="42,28 47,26 47,30" fill="currentColor"/>
</svg>
at least , under the low-freq circumstance

#### Important physical quantity in our modeling

what i want to expressed is that
the $I_D-v_{GS}$ and $I_D-v_{DS}$ curve in `ADE L` simulation is not first-order approximation , 
it is a version that strives to be as accurate as possible.

but these physical quantity ($g_m=\frac{\partial I_D}{\partial v_{GS}},\quad g_{ds}=\frac{\partial I_D}{\partial v_{DS}},\quad g_{mb}=\frac{\partial I_D}{\partial v_{BS}}$) themselves 
are defined in first-order derivative ，
so $g_m$ , $g_{ds}$ , $g_{mb}$ are first order used to analyze small signal situation near different DC OP
in hand-write analysis , we can use letters to precisely express those first-order quality 

but the numbers we got from the simulator are approximation physical quantity 
$g_{?}=\Delta I_D/\Delta v_{?}$

the simulator extract these first order approximation physical quantity $g_{?}=\Delta I_D/\Delta V_{?}$ 
from the  I_D-v_{GS} and I_D-v_{DS} curve at different DC operating point

I target these threeg_m , g_{ds} , g_{mb}  parameters ， not others , other can be have higher order

#### Modeling process
  
However, 
we cannot draw several devices to simulate an NMOS without justification.
Instead, 
mathematical theories
[[Scale Calculus#3.3 泰勒公式]] & [[Scale Calculus#2.4 隐函数及由参数方程确定的函数的导数]]
should be used 
for modeling and constructing a approximation circuits 
with good approximation performance.

here are the process below:


$$\frac12 \mu_n C_{ox} (V_{b}+v_{gs}-V_{TH})^2 \big[1+\lambda(V_{GS0}+v_{ds})\big] = \frac12 \mu_n C_{ox} (V_b-V_{TH})^2 \big(1+\lambda V_{DS0}\big) + \mu_n C_{ox} (V_b-V_{TH})(1+\lambda V_{DS0}) v_{gs} + \frac{1}{r_{o}} v_{ds}$$

![[Pasted image 20261114144156.png]]

### 输出特性曲线和转移特性曲线
#### 增强型
![[576233532797105ed6fbd3126633fc3.jpg]]
![[c2acf3b38d809eb1d7e0a9f66755521.jpg]]
#### 耗尽型
![[1fe63fa67b89dcf9061afe46aad5966.jpg]]

![[4d8ed0e4e62f63510d6f497ac1e83c2.jpg]]

![[3109e559896a8aa3952938db2212621.jpg]]


## 交流信号字母表示规定
在模电中，以基极电流为例，直流电流分量、交流电流分量、叠加的总电流分量的字母大小写规定如下：
• 直流电流分量：用大写字母、大写下标表示，如I_B（或I_{BQ}），表示基极的直流量（或静态电流）。

• 交流电流分量：==大写字母、小写下标==表示交流有效值，如$I_b$；==小写字母、小写下标==表示==交流瞬时值==，如$i_b$；==大写字母、小写下标==表示交流复数值，如$\dot{I}_b$ 。

• 叠加的总电流分量：用==小写字母、大写下标==表示，如$i_B$，表示包含直流量的瞬时总量，即$i_B= I_{BQ}+i_b$。

集电极电流和发射极电流的表示方法与基极电流类似，只需将下标B换成C或E即可。



# Amplifier circuits using the above components

现在这里默认是在<mark style="background: #ABF7F7A6;">中低频区</mark>讨论的，所以画直流和交流等效电路图时C1,C2,CE近似为短路。但是由于中低频，扩散电容和势垒电容都可忽略，所<mark style="background: #ABF7F7A6;">等效电路中无新的地方多了通路</mark>。

## Analysis of BJT Common-Emitter Amplifier
### Basic circuit structure

![[8bf7b2499e7a3e92b047bea82714901 1.jpg]]

### Linearization of Low-Frequency Circuits

After approximating and simplifying the nonlinear device as a linear device
The circuit can apply the superposition theorem.

### 5.2.2 直流工作分析

用例题说明:
+ 作业1画直流通路：有电容的地方就断路。$U_{CEQ}$是提供直流工作点电压地。
```image-layout-a
![[Pasted image 20250520145806.png]]
![[Pasted image 20250520145820.png]]
```
+ 作业2画直流通路：
```image-layout-a
![[Pasted image 20250520150022.png]]
![[Pasted image 20250520150112.png]]
```
	
+ 而且可以用戴维南化简电路![[Pasted image 20250520150305.png]]
### 5.2.3 交流工作分析




![[Pasted image 20250619224621.png]]
#### 主要指标

##### 1. 电压放大倍数（电压增益） $A_u$

由 5.2.6 可知，输出电压 $U_o$ 为：

$$
U_o = -I_c (r_{ce} \parallel R_c \parallel R_L) = -\beta I_b (r_{ce} \parallel R_c \parallel R_L) \tag{5.2.1}
$$

$$
I_b = \frac{U_i}{r_{be}} \tag{5.2.2}
$$

所以：

$$
A_v = \frac{U_o}{U_i} = -\beta \frac{(r_{ce} \parallel R_c \parallel R_L)}{r_{be}} \tag{5.2.3}
$$

一般情况下，晶体管的输出电阻 $r_{ce} \gg R_c \parallel R_L$，故：

$$
A_v = \frac{U_o}{U_i} = \frac{\beta (R_c \parallel R_L)}{r_{be}} \tag{5.2.4}
$$

式中：$r_{be}$ 为基极与发射极之间的交流电阻，工作点电流 $I_{CQ}$ 越大，$r_{be}$ 越小：

$$
r_{be} = r'_{bb} + (1 + \beta) r_e = r'_{bb} + (1 + \beta) \frac{26\,\text{(mV)}}{I_{CQ}\,\text{(mA)}} \tag{5.2.5}
$$

---

##### 2. 输出电阻 $R_o$

求输出电阻时电流分析，与求输入电阻时的方法相同[[Introduction to Analog Electronic Technology#3. 输入电阻 $R_i$]]

根据输出电阻 $R_o$ 的定义，令 $U_s = 0$，$R_L$负载那条线 开路，在输出端加电压 $U_o$，求输出电流 $I_o$（也就氏电路分析，求电源内阻的外加电源法[[Basics of circuit analysis#2.7 等效电源定理]]）：

因为 $U_i = 0$，所以 $I_b = 0$，受控源 $\beta I_b = 0$，故输出电阻 $R_o$ 为：

$$
R_o = \frac{U_o}{I_o} = r_{ce}  \parallel R_c  \approx R_c \tag{5.2.6}
$$ 

参照图 5.2.4(b) 输出回路的模型，$A_v$ 也有另一种求法：即先求开路放大倍数 $A_{v0}$（$R_L$ 开路）：

$$
A_{v0} = \frac{-\beta R_c}{r_{be}} \tag{5.2.7}
$$

而后将输出开路电压 $A_{v0} U_i$ 给 $R_o$ 与 $R_L$ 分压得：

$$
A_v = \frac{R_L}{R_o + R_L} A_{v0} = \frac{-\beta (R_c \parallel R_L)}{r_{be}}
$$

可见，上式结论与式 (5.2.4) 是相同的。

---

##### 3. 输入电阻 $R_i$

求输入电阻时电流分析(用KCL)
```image-layout-a
![[Pasted image 20250513113506.png]]
![[Pasted image 20250513113625.png]]
```

由图 5.2.6 可知，放大器的输入电阻 $R_i$ 为：

$$
R_i = \frac{U_i}{I_i} = R_{B1} \parallel R_{B2} \parallel r_{be} \tag{5.2.8}
$$

如果基极偏置电阻 $R_{B1} \parallel R_{B2} \gg r_{be}$，则：

$$
R_i \approx r_{be} \tag{5.2.9}
$$
## 5.2 共集电极放大器分析
+ 电路图：![[455f8160d02578e3c8967c554ad67fe.jpg]]
### 三种组态放大器总结
| 性能指标                | 共射                                                                     | 共集                                                                                                 | 共基                                                                                             |
| ------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| 电流增益$A_{i}$ - 表达式   | $\beta$                                                                | $(1 + \beta)$                                                                                      | $\alpha$                                                                                       |
| 电流增益$A_{i}$ - 数值    | 100                                                                    | 101                                                                                                | 0.99                                                                                           |
| 电压增益$A_{u}$ - 表达式   | $-\frac{\beta R_{L}'}{r_{be}}$                                         | $\frac{(1 + \beta)R_{L}'}{r_{be}+(1 + \beta)R_{L}'}$                                               | $\frac{\beta R_{L}'}{r_{be}}$                                                                  |
| 电压增益$A_{u}$ - 数值    | -142.8                                                                 | 约等于 1                                                                                              | 142.8                                                                                          |
| 输入电阻$R_{i}$ - 表达式   | $r_{be}\parallel R_{B}$                                                | $(r_{be}+(1 + \beta)R_{L}')\parallel R_{B}$                                                        | $\frac{r_{be}}{1 + \beta}\parallel R_{E}$                                                      |
| 输入电阻$R_{i}$ - 数值    | 约 1.4 kΩ                                                               | 203.4 kΩ$\parallel R_{B}$                                                                          | 约 14 Ω                                                                                         |
| 输出电阻$R_{o}$ - 表达式   | $R_{C}$                                                                | $\frac{R_{s}+r_{be}}{1 + \beta}\parallel R_{E}$                                                    | $R_{C}$                                                                                        |
| 输出电阻$R_{o}$ - 数值    | 2 kΩ                                                                   | 约 24 Ω                                                                                             | 2 kΩ                                                                                           |
| 源电压增益$A_{us}$ - 表达式 | $A_{us}=\frac{R_{i}}{R_{s}+R_{i}}A_{u}$                                | $A_{us}=\frac{R_{i}}{R_{s}+R_{i}}A_{u}$                                                            | $A_{us}=\frac{R_{i}}{R_{s}+R_{i}}A_{u}$                                                        |
| 源电压增益$A_{us}$ - 数值  | 约等于 - 83                                                               | 约等于 1                                                                                              | 约等于 2                                                                                          |
| 特点及用途               | $A_{i}$和$\vert A_{u}\vert$均较大；输出电压与输入电压反相；$R_{i}$和$R_{o}$一般，应用广泛，作主放大器 | $\vert A_{i}\vert$较大，但$A_{u}\leq1$，输出电压与输入电压同相，且为 “跟随关系”；$R_{i}$很高，$R_{o}$很低。可用作输入级、输出级以及起隔离作用的中间级 | $\vert A_{i}\vert\lt1$，但$A_{u}$较大，输出电压与输入电压同相；$R_{i}$很低，$R_{o}$一般。源电压增益很小，用得较少。但高频特性较好，可用于宽带放大 |
## 5.6 图解法分析


以共射级为例：
+ 总的电路图![[1936a93ae7f791c9f91c6ddf86c3cec.jpg]]
+ 直流通路和交流通路![[82c6d0651a46cebd8c9b10041c2937d.jpg]]

### 5.6.2 直流负载线与直流工作点（Q点）

#### 一、基本关系

晶体管的电流电压关系可由两类方程描述：

##### 1. 晶体管特性曲线方程
$$
i_C = f(u_{CE})
$$

表示在不同基极电流 $i_B$ 下，$i_C$ 与 $u_{CE}$ 的关系。

##### 2. 直流负载线方程
$$
u_{CE} = U_{CC} - i_C R_C
$$

这是由外电路决定的线性关系。

---

#### 二、直流负载线的绘制

直流负载线是一条直线，只需确定两个端点：

- 当 $i_C = 0$ 时：
  $$
  u_{CE} = U_{CC}
  $$
  → 横轴截点（N点）

- 当 $u_{CE} = 0$ 时：
  $$
  i_C = \frac{U_{CC}}{R_C}
  $$
  → 纵轴截点（M点）

连接 M、N 两点即可得到直流负载线。

##### 负载线斜率
$$
k = -\frac{1}{R_C}
$$

---

#### 三、静态工作点（Q点）

##### 1. 定义

直流负载线与某一条对应基极电流 $i_B = I_{BQ}$ 的输出特性曲线的交点，即为：

> **静态工作点 Q 点**

---

##### 2. Q点坐标怎么找


找两点就可以连成直线
令 $i_C = 0$，$u_{CE} = U_{CC}$，在横轴上找到 N 点，
而令 $u_{CE} = 0$，则 $i_C =U_{CC}/R_c$，在纵轴上找到 M 点，
故图中 MN 直线就是直流负载线，其斜率为 $-1/R_C$。

再根据具体的偏置电路算出 $I_{BQ}$，
那么直流负载线 MN 与 $i_B = I_{BQ}$ 所对应的特性曲线的交点就是直流工作点 Q 点，

Q 点所对应的坐标即工作点的集电极电流和集电极电压 $I_{CQ}$、$U_{CEQ}$。

---

## Analysis of circuit with MOSFET

### Approximation modeling (DC circuit &  AC Small-signal) of low frequency circuit with MOSFET


Now I'm going to introduce a strong mathematical way to model the circuit with a single MOSFET, but here we need some previous mathematical knowledge

The first thing we need to review is to define a function. A function can be seen as several scalar variables as input and some scalar variables as output, but it can also be seen as several vectors as input and several vectors as output

Details can be seen in this link :
https://chat.deepseek.com/share/uah3d197p5sci1lh74

This mathematical way 
[[Matrix calculus]]
Should be introduced?
### Analysis of MOSFET Common-source amplifier circuit


#### Linearization of Low-Frequency , than Split the circuit to the Superposition of DC circuit and AC circuit

After approximating and simplifying the nonlinear device as a linear device
Specific MOSFET linearization approximation below
[[Introduction to Analog Electronic Technology#Low-frequency , small-signal , linearized equivalent model for MOSFET]]
![[Pasted image 20261106114459.png]]

Than the circuit can apply the superposition theorem.
The specific superposition of linear circuit below
[[Basics of circuit analysis#2.5.2 Superposition Theorem for Linear Circuits (Zero-State Response)]]

![[131d98924ef363e8b00c5b25e0826fc3.jpg]]




# 7 Frequency Response of Amplifier

## 7.1 Concepts of frequency characteristics and frequency distortion
1. 非线性失真（频率分量的输入输出已经不满足线性关系，冒出了几波的谐波分量）
	+ 原因：非线性元件存在
2. 线性失真（每个频率分量的输入输出还满足线性关系，但是他们叠加在一起就不对了）
	+ 原因：电路中有电容电感，对不同频率的信号响应不一样
	+ 振幅频率失真（频率成分不变，但是某个频率的振幅变了）
	+ 相位频率失真（频率成分不变，但是某个频率的相位变了）![[Pasted image 20250401103536.jpg]]

谐波失真、互调失真属于非线性失真，瞬态失真与线性失真和非线性失真都有一定联系，具体如下：

谐波失真与非线性失真

• 谐波失真是指信号在传输或处理过程中产生了原信号频率整数倍的谐波分量。这是由于系统的非线性特性导致的，当输入信号通过非线性元件时，会产生新的频率成分，从而造成信号失真，属于非线性失真。

互调失真与非线性失真

• 互调失真是指当两个或多个不同频率的信号同时通过一个非线性系统时，由于非线性作用，会产生这些信号频率的和、差以及它们的谐波组合频率成分，从而导致信号失真，也是非线性失真的一种表现形式。

瞬态失真与线性失真和非线性失真

• 瞬态失真是指系统对快速变化的信号的响应能力不足而导致的失真。一方面，线性系统中由于存在有限的带宽、相移等因素，可能会使瞬态信号的上升沿、下降沿或脉冲形状发生变化，产生线性瞬态失真。另一方面，非线性系统中的非线性特性也可能导致瞬态失真，例如放大器在大信号输入时进入非线性区，会使瞬态信号产生削波等失真现象，这属于非线性瞬态失真。所以瞬态失真与线性失真和非线性失真都有关系。


### 波特图
+ 这是一个半对数坐标图[[Electricity#对数坐标事怎么画出来的？]]
![[Pasted image 20250408111043.jpg]]

#### 在屏幕上画波特图
+ 若要以100pixel扩大十倍，而且从0开始
+ 要计算坐标$x$显示在第几个像素$P_{display}$？有公式：显示像素坐标$P_{display}=100 lg(x)$，（$x$为要表示在坐标轴上的坐标值）
## 7.2 晶体管的高频小信号模型及高频参数

+ 现在这里默是在<mark style="background: #ABF7F7A6;">高频区</mark>讨论的，所以画直流和交流等效电路图时<mark style="background: #ABF7F7A6;">C1,C2,CE仍然近似为短路</mark>。但是由于高频，扩散电容和势垒电容都不可忽略，所以<mark style="background: #ABF7F7A6;">等效电路中有新的地方多了通路</mark>。
### 7.2.1 晶体管的高频小信号混合$\pi$型等效电路

+ 等效电路图怎么来的：就是晶体管低频小信号模型再加上扩散电容和势垒电容得来的
```image-layout-a
![[5306690756c7c636f40e528aaf82916.jpg]]
![[838caf4258d70a1558ff016cb554fd4.jpg]]
```
+ 所以高频小信号混合$\pi$型等效电路长这样：![[8d758c111d0d53ca37aeb53fa7910a0.jpg]]
### 7.2.2 晶体管的高频参数

## 7.3 共射放大器的高频响应
### 7.3.1 共射放大器的高频小信号等效电路
当频率较高时，隔直（耦合）电容  $C_1$、 $C_2$，旁路电容  $C_E$ 的容抗都很小，<mark style="background: #ADCCFFA6;">故在以前的分析计算中都视为“交流短路”</mark>。

+ 应用 高频小信号混合$\pi$型等效电路模型 的 共射放大器电路图![[9f5d85e3f53a77931a02d0e4203df47.jpg]]


### 7.3.2 密勒定理和高频等效电路的单项化模型
### 7.3.3 管子内部电容引入的频率响应和上限频率
### 7.3.4 负载电容引起的上限频率
### 估算总的上限频率
## 7.6 放大器低频区频率响应

+ 现在这里默是在<mark style="background: #ABF7F7A6;">低频区</mark>讨论的，所以画交流等效电路图时<mark style="background: #ABF7F7A6;">C1,C2,CE不能近似为短路</mark>。但是由于低频，扩散电容和势垒电容都可忽略，<mark style="background: #ABF7F7A6;">等效电路中无新的地方多了通路</mark>。

当频率较高时，隔直（耦合）电容  $C_1$、 $C_2$，旁路电容  $C_E$ 的容抗都很小，<mark style="background: #ADCCFFA6;">故在以前的分析计算中都视为“交流短路”</mark>，但当<mark style="background: #ADCCFFA6;">频率很低</mark>时，容抗增大，其上的交流压降再也不能忽略，就会导致放大倍数下降，并产生附加相移。<mark style="background: #ADCCFFA6;">所以电容不能忽略</mark>。作为工程估算，下面分别讨论三个电容对低频特性的影响，其模型如图7.6.1所示。

### 这三个电容会引起下限频率
### 总的下限频率的估算

## 解电路
#### 直接列方程解
#### 叠加原理


# 集成运算放大器的基本应用
## 理想运放鱼负反馈(草稿)
+ 负反馈信号模型分析
![[Pasted image 20250513161335.jpg]]
+ 一个具体放大器套到负反馈信号模型中的实例![[Pasted image 20250513161436.jpg]]

## 无源一阶高通滤波器
### 电路结构
![[Pasted image 20250516112327.png]]
## 无源低通滤波器

### 一、电路结构
- **组成**：电阻（$R$）与电容（$C$）串联，输出电压取自电容两端。  
- **示意图**：  
  ![[Pasted image 20250516112402.png]]


## 二、截止频率公式
### 1. 核心公式
$$
f_c = \frac{1}{2\pi RC}
$$  
- **单位**：  
  - $R$：欧姆（$\Omega$）  
  - $C$：法拉（$F$）  
  - $f_c$：赫兹（$Hz$）

### 2. 角频率公式
$$
\omega_c = \frac{1}{RC} \quad (\omega_c = 2\pi f_c)
$$


## 三、公式推导逻辑
1. **传递函数**：  
   $$
   H(s) = \frac{1}{1 + sRC} \quad (s = j\omega \text{ 为复频率})
   $$  
2. **幅度响应**：  
   $$
   |H(j\omega)| = \frac{1}{\sqrt{1 + (\omega RC)^2}}
   $$  
3. **3dB截止条件**：  
   当 $|H(j\omega)| = \frac{1}{\sqrt{2}}$ 时，解得：  
   $$
   \omega_c RC = 1 \quad \Rightarrow \quad f_c = \frac{1}{2\pi RC}
   $$


## 四、物理意义
- **通带特性**：$f < f_c$ 时，电容容抗大，信号近似直通。  
- **阻带特性**：$f > f_c$ 时，容抗减小，信号衰减，斜率为 $-20\text{dB/十倍频程}$。  
- **3dB含义**：功率衰减 $3\text{dB}$（幅度衰减至 $70.7\%$）。


## 五、示例计算
**案例**：$R = 1000\Omega$，$C = 10\mu F$  
**计算过程**：  
$$
f_c = \frac{1}{2\pi \times 1000 \times 10 \times 10^{-6}} = \frac{1}{0.02\pi} \approx 15.92\text{Hz}
$$


在低通滤波器中，** 特征频率（Characteristic Frequency）** 通常是指用于描述滤波器频率响应特性的关键频率点，不同场景下可能有不同定义，但其核心是反映滤波器从 “通带” 到 “阻带” 的过渡特性。以下是常见的定义与说明：

### 一、最常用定义：**截止频率（Cutoff Frequency, $f_c$）**

#### 1. **物理意义**

截止频率是低通滤波器中最核心的特征频率，定义为：

  

- 当信号频率等于 $f_c$ 时，滤波器的**幅度响应下降至通带最大幅度的 $\frac{1}{\sqrt{2}}$（约 70.7%）**，对应的功率衰减为 **3 dB**（功率是幅度的平方，$10\lg(\frac{1}{2}) \approx -3\text{dB}$）。
- 它标志着滤波器从 “通带”（信号基本无衰减通过）过渡到 “阻带”（信号开始显著衰减）的临界点。

#### 2. **数学表达**

对于一阶 RC 低通滤波器（传递函数 $H(j\omega) = \frac{1}{1 + j\omega RC}$），截止频率为：$f_c = \frac{1}{2\pi RC}$ 此时幅度响应为：$|H(j\omega_c)| = \frac{1}{\sqrt{2}} \approx 0.707$

### 二、其他相关特征频率

在更复杂的滤波器（如高阶滤波器、巴特沃斯 / 切比雪夫滤波器等）中，可能涉及其他特征频率：

#### 1. **通带边缘频率（Passband Edge Frequency）**

- **定义**：通带内允许的最大频率，此时信号衰减不超过某个指定值（如 $-3\text{dB}$、$-1\text{dB}$ 等，具体取决于设计要求）。
- **与截止频率的关系**：
    - 若通带衰减标准为 $-3\text{dB}$，则通带边缘频率等于截止频率 $f_c$。
    - 若通带衰减要求更严格（如 $-0.5\text{dB}$），则通带边缘频率小于 $f_c$。

#### 2. **阻带边缘频率（Stopband Edge Frequency）**

- **定义**：阻带内要求信号衰减超过某个指定值（如 $-20\text{dB}$、$-40\text{dB}$ 等）的最小频率。
- **作用**：用于衡量滤波器对高频信号的抑制能力（如 “在 $f_s = 1\text{kHz}$ 处衰减不低于 $-30\text{dB}$”）。

#### 3. **转折频率（Corner Frequency）**

- **定义**：与截止频率 $f_c$ 含义接近，通常指滤波器频率响应曲线斜率发生明显变化的频率点（如一阶滤波器的 $f_c$ 处，斜率从 $0\text{dB/十倍频程}$ 变为 $-20\text{dB/十倍频程}$）。
- **适用场景**：常用于描述简单滤波器（如 RC、RL 电路）的频率特性，有时与截止频率混用。

### 三、特征频率的核心作用

1. **界定通带与阻带**： 明确滤波器允许信号通过的频率范围（$f < f_c$）和抑制信号的频率范围（$f > f_c$）。
2. **衡量滤波性能**：
    - 截止频率 $f_c$ 决定了滤波器的 “带宽”（低通滤波器带宽即 $f_c$）。
    - 高阶滤波器的特征频率（如通带 / 阻带边缘频率）反映其过渡带的陡峭程度（如巴特沃斯滤波器在 $f_c$ 处斜率为 $-20n\text{dB/十倍频程}$，n 为阶数）。
3. **指导电路设计**： 根据需求设定特征频率（如音频滤波取 $f_c = 20\text{kHz}$），并计算元件参数（如 RC 值）。

# 8 反馈
什么单边共源极放大倍数的一半
## 8.1 反馈的基本概念及基本方程


## 还有个什么相位条件45度啥的是什么？
## 还有迟滞比较器看完，三角波方波发生电路振荡器知道原理
## 什么直接带入虚短虚断？

## 做题感悟
+ 注意倍数的单位是1还是dB





| 发射结（BE） | 集电结（BC） | 工作区                   | Base 中少数载流子分布             | 物理机理                          |
| ------- | ------- | --------------------- | ------------------------- | ----------------------------- |
| 反偏      | 反偏      | 截止区（Cutoff）           | 基本为热平衡浓度无明显空间梯度           | 无载流子注入，仅有反向饱和电流               |
| 正偏      | 反偏      | 放大区（Forward Active）   | 在 BE 结处最高，沿 base 向 BC 结递减 | 发射区大量注入电子，扩散穿越 base，被 BC 电场扫入 |
| 正偏      | 正偏      | 饱和区（Saturation）       | 整个 base 浓度升高，梯度显著减小       | BE、BC 同时注入，集电区“拉不走”载流子        |
| 反偏      | 正偏      | 反向放大区（Reverse Active） | 浓度分布方向反转                  | 载流子由 collector 注入，发射区效率极低     |


