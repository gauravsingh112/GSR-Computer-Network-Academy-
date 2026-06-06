# 🎓 GSR Academy — Elite Computer Networking Course

[![Progress](https://img.shields.io/badge/Progress-3%20%2F%2024%20Chapters-cyan?style=for-the-badge&logo=gitbook)](file:///f:/Learning/Computer%20Network/CN%20FULL%20Course/curriculum.md)
[![License](https://img.shields.io/badge/License-MIT-violet?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-emerald?style=for-the-badge&logo=linux)](https://github.com)
[![Topic](https://img.shields.io/badge/Focus-First%20Principles-blueviolet?style=for-the-badge)](https://github.com)

Welcome to **GSR Academy**, an elite-grade, self-paced training curriculum designed to take you from an absolute networking novice to a professional network architect and security engineer.

No sugarcoating, no unnecessary simplifications. We teach computer networking from **first principles**—bridging the gap between physical hardware signals, operating system kernel queues, transport layers, and enterprise deployments.

---

## 🚀 Interactive Dashboard & Web Application

The course comes packaged with a premium, fully responsive (mobile-friendly), and theme-aware web application (`index.html`) to visualize concepts, play animations, run labs, and test your knowledge.

```
┌─────────────────────────────────────────────────────────────────┐
│  GSR ACADEMY                                         ☀️ / 🌙     │
├─────────────────────────────────────────────────────────────────┤
│  📖 Theory               ▶ Animations  🔬 Labs      🎯 Quiz     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  [NIC PHY/MAC] ───DMA───► [Kernel RAM] ───IRQ───► [CPU Cache]   │
│                                                                 │
│  Frame Serialized:                                              │
│  [ 0x12 ] [ 0x34 ] [ 0x56 ] [ 0x78 ] ───► [ TCP Destination ]  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Key Features of the Web App
*   **Dual Theme Toggle**: Instantly switch between Day (Light) and Night (Dark) modes.
*   **Interactive ASCII Player**: Visualize complex timelines like the TCP 3-way handshake, DMA packet transfers, and speculatively executed CPU pipelines frame-by-frame.
*   **Self-Grading Quiz Engine**: Immediate assessment grading with detailed explanations and milestone awards.
*   **Code Sandbox Copying**: One-click copy buttons for Python, PowerShell, and Bash lab scripts.

---

## 🛠️ The 10-Stage Learning Philosophy

For every single chapter, we follow an uncompromising, multi-dimensional sequence:

1.  **Layman Explanation**: Complex networking models translated into intuitive everyday analogies (e.g., telephone exchanges, restaurants, locks, postal routes).
2.  **Visual Learning**: High-fidelity ASCII diagrams detailing system layers, packet headers, memory architectures, and state machines.
3.  **Practical Examples**: Hands-on shell commands (`Format-Hex`, `xxd`, `ss`, `netstat`, `tcpdump`) to see live operations.
4.  **Technical Explanation**: Standard compliance details, RFC references, POSIX BSD Socket specifications, and parameters.
5.  **Deep Internal Working**: Low-level kernel paths (DMA rings, MSI-X hardware interrupts, NAPI polling, memory alignment, page caching).
6.  **Enterprise Perspective**: Architectural scaling designs (NUMA node pinning, `SO_REUSEPORT` core balance, `epoll` loops, DPDK kernel bypass).
7.  **Security Perspective**: Analysis of attack vectors (SYN flooding, bit-flipping, integer overflows, memory attacks like Spectre/Rowhammer) and modern mitigation techniques (SYN cookies, AEAD encryption).
8.  **Troubleshooting Case Studies**: Deep-dives into real-world server outages, backlogs, connection drops, and character corruption.
9.  **Interview Q&A**: Crucial theoretical questions compiled from FAANG-level engineering loop interviews.
10. **Revision Sheet**: Pocket cheat sheet summarizing states, parameters, commands, and structures.

---

## 🗺️ Curriculum Progress Tracker

### 🔴 Module 1: Computer Fundamentals (In Progress)
*   [x] **Chapter 1: Data Representation**
    *   *Core*: Binary, Hexadecimal, ASCII, Unicode (UTF-8 bytes), Two's Complement, Endianness, DMA.
    *   *Labs*: Hex patching, struct IP packet parsing, JSON vs Binary serialization benchmarks.
*   [x] **Chapter 2: Memory, CPU, and Storage Architecture**
    *   *Core*: Registers, L1/L2/L3 caches, SRAM vs DRAM, NVMe storage lanes, CPU pipelines, Context switching, NUMA nodes, DPDK.
    *   *Labs*: Sequential vs strided cache locality profiling, random vs sequential disk speed benchmarks, heap allocator overhead.
*   [x] **Chapter 3: Operating System Networking Basics**
    *   *Core*: POSIX BSD Socket API, TCP state machines, `sk_buff` layout, NAPI interrupt polling, Netfilter, namespaces, `epoll` loops.
    *   *Labs*: Python TCP client/server, raw UDP DNS resolver construction, tcpdump handshake capture, `select` vs `epoll` benchmark.

### 🔴 Upcoming Modules
*   **Module 2: Network Basics** — LAN, WAN, SAN, VPN, and network topologies.
*   **Module 3: The OSI Model** — Layer 1 through Layer 7 protocol flows.
*   **Module 4: TCP/IP Model** — Real-world Internet architectural components.
*   **Module 5: Physical Layer** — Cable physics, line encodings, fiber optics.
*   **Module 6: Ethernet & Layer 2** — MAC addresses, ARP, switching tables.
*   **Module 7: IP Addressing** — Subnetting, VLSM, CIDR, NAT/PAT.
*   **Module 8: Routing & Protocols** — Static routing, OSPF, EIGRP, BGP.
*   ...and 16 more modules covering Container Networking, Cloud Networks, OT/SCADA, and Hyperscale routing.

---

## 💻 Running Locally

To load the interactive course book, simply double-click the `index.html` file or launch it in your browser:

### Windows (PowerShell)
```powershell
Start-Process "index.html"
```

### Linux / macOS
```bash
# Double-click index.html or open via terminal:
xdg-open index.html || open index.html
```

To run the Chapter 3 raw DNS resolver benchmark:
```bash
python "Module_01_Computer_Fundamentals/Chapter_03_OS_Networking_Basics/labs/dns_raw.py"
```

---

## 🤝 Contributing & License

This curriculum is developed under the MIT License. Contributions to labs, assessment questions, or curriculum expansions are welcome!

*GSR Academy — Master computer networking from first principles.*
