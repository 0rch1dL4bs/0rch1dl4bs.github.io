+++
title = "Reverse Engineering"
weight = 60
chapter = false
description = "Reverse engineering for CTF: static/dynamic analysis of binaries (ELF, PE, APK, firmware), decompilation, anti-analysis, and automation."
+++


## A. Overview

Reverse Engineering (RE) in CTF is the process of analyzing compiled programs — without source code — to understand their logic, extract hidden data (flags, keys, algorithms), or identify vulnerabilities for exploitation. It bridges the gap between **binary exploitation (pwn)** and **cryptography**, often requiring both static analysis (reading disassembly/decompilation) and dynamic analysis (debugging, tracing, instrumentation).

RE challenges come in many forms: Linux ELF (x86, x64, ARM, MIPS), Windows PE (.exe, .dll), Android APK/DEX, iOS Mach-O, firmware images, and interpreted bytecode (Python .pyc, Java .class, .NET, Lua, V8 bytecode). The flag may be a hardcoded string, the output of an algorithm, a key verified by the program, or a vulnerability to trigger.

**Role in CTF:** RE is often the "gatekeeper" category — many pwn, crypto, and forensic challenges require RE skills to understand the target before exploitation. Dedicated RE challenges test: algorithm reconstruction, anti-debug/anti-VM bypass, obfuscation removal, protocol reversal, and license/keygen systems.

**Real-world relevance:** RE is core to malware analysis, vulnerability research, DRM/copy protection analysis, interoperability, and legacy system maintenance. Tools and techniques (Ghidra, IDA, Frida, dynamic tracing) are industry-standard.

---

## B. Learning Objectives

By completing this category, learners will be able to:

1. **Perform static analysis** on ELF, PE, APK, Mach-O, and firmware using Ghidra, IDA Free, Binary Ninja, Radare2
2. **Navigate assembly** (x86, x64, ARM64, MIPS): control flow, calling conventions, stack frames, common patterns
3. **Use decompilers** effectively: understand pseudo-code, rename variables, define structures, fix types, cross-reference
4. **Conduct dynamic analysis** with GDB, WinDbg, Frida, radare2 debug, x64dbg: breakpoints, memory inspection, register tracking
5. **Bypass anti-analysis:** anti-debug, anti-VM, anti-dump, packing, obfuscation (control flow flattening, opaque predicates, string encryption)
6. **Reverse algorithms:** Reconstruct cryptographic routines, key checks, license validation, custom encodings
7. **Automate analysis** with Ghidra/IDA Python APIs, r2pipe, Frida scripts, angr symbolic execution
8. **Analyze mobile/firmware:** APK (JADX, apktool), iOS (class-dump, Frida), firmware (binwalk, extract, emulate)

---

## C. Core Concepts

### Beginner
- **Assembly Fundamentals:** Registers, flags, instructions (mov, arith, logic, cmp/test, jcc, call/ret, push/pop, lea), addressing modes
- **Calling Conventions:** x86 cdecl/stdcall, x64 System V AMD64 / Microsoft x64, ARM AAPCS — argument passing, return values, stack cleanup
- **Stack Frames:** Prologue/epilogue, base pointer (RBP/EBP), local variables, saved registers, shadow space (Windows x64), red zone (Linux x64)
- **Control Flow Graph (CFG):** Basic blocks, edges, loops (while/for → cmp + jcc), switches (jump tables), function boundaries
- **Data Representations:** Endianness, integers (signed/unsigned, 8/16/32/64), floats (IEEE 754), pointers, arrays, structs, strings (C-style, Pascal, UTF-16)
- **File Formats:** ELF (sections, segments, dynamic linking, GOT/PLT), PE (headers, sections, imports/exports, resources), Mach-O, DEX/APK
- **Tool Basics:** Ghidra (import, analyze, decompile, navigate), IDA Free (similar), Binary Ninja (demo), Radare2/Cutter, `file`, `readelf`, `objdump`, `strings`, `nm`, `ldd`

### Intermediate
- **Decompiler Mastery:** Variable renaming, type creation (structs, enums, function signatures), retype, cross-references (XREFs), graph view, pseudo-code vs assembly
- **Pattern Recognition:** Common constructs (loops, switches, recursion, virtual functions, exception handling, TLS callbacks)
- **C++ Analysis:** Vtables, RTTI, name mangling (Itanium/MSVC), constructors/destructors, inheritance, virtual calls, STL containers in memory
- **Anti-Debug/Anti-VM:** `ptrace`, `IsDebuggerPresent`, `CheckRemoteDebuggerPresent`, `NtGlobalFlag`, timing checks (RDTSC), CPUID, hardware breakpoints detection
- **Packing/Unpacking:** UPX (manual `upx -d` or ESP trick), custom packers — find OEP (Original Entry Point), dump memory, rebuild imports
- **String/Constant Decryption:** XOR, RC4, AES, custom — identify routine, extract key, script decryption (Ghidra/IDA Python, Frida)
- **Dynamic Analysis:** GDB (breakpoints, watchpoints, `layout asm`, `x/i`, `x/s`, `info reg`, `bt`), Frida (hook, trace, modify, intercept), x64dbg (Windows)
- **Mobile RE:** Android (JADX decompile, smali, apktool, Frida), iOS (class-dump, Hopper, Frida, objection)

### Advanced
- **Obfuscation:** Control flow flattening (dispatcher + opaque predicates), opaque predicates, mixed boolean-arithmetic (MBA), virtualization (VMProtect, Themida, custom VM), symbol stripping
- **Symbolic Execution:** angr (path constraints, state exploration, concretization), Triton, Miasm — solve for input reaching target
- **Binary Diffing:** BinDiff, Diaphora, Ghidra Version Tracking — patch analysis, vulnerability correlation
- **Firmware/Embedded:** binwalk extraction, U-Boot, kernel, rootfs, QEMU user-mode/system-mode emulation, JTAG/SWD debugging
- **Hardware/Side-Channel:** Power analysis, fault injection, JTAG, UART, SPI/I2C sniffing (rare in CTF, but exists)
- **Compiler Internals:** LLVM IR, GCC RTL, optimization passes, link-time optimization (LTO) effects on RE
- **Deobfuscation Automation:** Synthesis-based (SMT), pattern matching, ML-assisted (emerging)

---

## D. Technical Topics

| Subtopic | Key Concepts |
|----------|--------------|
| **x86/x64 Assembly** | Registers (RAX..R15), FLAGS, addressing ([base+index*scale+disp]), common idioms (LEA arithmetic, XOR zero, TEST/JCC) |
| **ARM64 Assembly** | Registers (X0-X30, W0-W30), condition codes, load/store (LDR/STR), calling convention (X0-X7 args), PAC (Pointer Auth) |
| **ELF Internals** | `ehdr`, `phdr`, `shdr`, `.text`, `.data`, `.bss`, `.rodata`, `.got`, `.plt`, `.dynsym`, `.dynstr`, `.rela.dyn`, `.rela.plt`, `DT_NEEDED`, `DT_STRTAB` |
| **PE Internals** | DOS header, NT headers, Optional header, Section headers, Import/Export tables, Resource directory, TLS callbacks, Delay-load |
| **Dynamic Linking** | PLT/GOT resolution (lazy vs immediate), `ld.so`, `ldd`, `LD_PRELOAD`, `LD_LIBRARY_PATH`, symbol versioning, IFUNC |
| **Ghidra Scripting** | FlatProgramAPI, `getFunctionContaining`, `getGlobalFunctions`, `setName`, `createStruct`, `decompileFunction`, `monitor` |
| **IDA Python (idaapi/idc/idautils)** | `ida_funcs`, `ida_bytes`, `ida_name`, `ida_xref`, `ida_hexrays` (decompiler API), `ida_segment` |
| **Frida JavaScript API** | `Interceptor.attach`, `Module.findExportByName`, `Memory.readUtf8String`, `NativeFunction`, `Java.perform`, `ObjC.classes` |
| **angr Symbolic Execution** | `Project`, `State`, `SimulationManager`, `claripy.BVS`, `state.solver.add`, `state.mem`, `explore(find=, avoid=)` |
| **Control Flow Flattening** | Dispatcher loop, state variable, opaque predicates, basic block reordering — recovery via pattern matching or symbolic execution |
| **Virtualization Protectors** | Custom bytecode, interpreter loop, handler table — devirtualization via lifting to IR or pattern matching |
| **Android RE** | DEX format, smali syntax, JADX decompilation, APK structure (Manifest, resources, lib/, assets/), ProGuard/R8 obfuscation |
| **iOS RE** | Mach-O, dyld_shared_cache, Objective-C runtime (msgSend, classes, selectors), Swift metadata, FairPlay DRM basics |
| **Firmware RE** | binwalk signatures, squashfs/jffs2/yaffs2/ubifs extraction, kernel modules (.ko), device tree blobs (DTB), U-Boot env |

---

## E. Methodology and Workflow

### 1. Static Analysis (Ghidra/IDA/Binary Ninja)
```bash
# 1. File identification
file chall
checksec --file=chall

# 2. Strings & imports (quick wins)
strings -n 6 chall
readelf -s chall       # ELF symbols
objdump -T chall       # dynamic symbols
# Ghidra: Search -> For Strings, Search -> For Instructions

# 3. Entry point & main
# ELF: entry -> __libc_start_main -> main
# PE: entry -> WinMain / mainCRTStartup -> main
# Ghidra: Symbol Tree -> main / entry

# 4. Decompilation workflow
# - Rename variables (L key)
# - Set types (T key / right-click -> Set Type)
# - Create structs (right-click -> Create Structure)
# - Follow XREFs (X key)
# - Graph view (G key) for control flow
# - Function call tree (Window -> Function Call Graph)
```

### 2. Dynamic Analysis (GDB + pwndbg/GEF)
```bash
# Start debugging
gdb ./chall
# pwndbg commands:
# break main
# run
# context          # registers, stack, disasm
# telescope        # stack dump
# x/20xg $rsp      # examine stack
# info proc mappings  # memory map
# vmmap            # pwndbg: memory regions
# search "flag"    # search memory for string
# break *0x401234  # break at address
# continue
# ni / si          # next instruction / step into
# finish           # run to return
```

### 3. Frida Dynamic Instrumentation
```javascript
// frida_script.js
// Hook a function, log args/return
Interceptor.attach(Module.findExportByName(null, "strcmp"), {
    onEnter(args) {
        console.log("strcmp called:");
        console.log("  arg0: " + Memory.readUtf8String(args[0]));
        console.log("  arg1: " + Memory.readUtf8String(args[1]));
    },
    onLeave(retval) {
        console.log("  returned: " + retval.toInt32());
    }
});

// Hook custom function by address
Interceptor.attach(ptr("0x401234"), {
    onEnter(args) { /* ... */ }
});

// Bypass anti-debug
// Android: Java.perform(() => { ... })
// iOS: ObjC.classes.NSProcessInfo.allocate().init().isDebuggerAttached = false
```

### 4. Algorithm Reconstruction
1. **Identify the check function** — look for `strcmp`, `memcmp`, custom loops, crypto calls
2. **Trace input flow** — from `argv`, `stdin`, file, network → to check
3. **Recognize patterns:** XOR, ADD/SUB, ROL/ROR, table lookup, CRC, AES, custom
4. **Extract constants** — keys, S-boxes, magic numbers, polynomial coefficients
5. **Reimplement in Python** — verify against known input/output, then solve for flag

### 5. Unpacking Workflow
```bash
# UPX (most common)
upx -d packed_chall -o unpacked_chall
# If fails: ESP trick in GDB
# break *entry_point
# run
# finish  # until tail jump
# dump memory (gdb: dump memory unpacked.bin $rsp $rsp+0x100000)

# Custom packer:
# 1. Find OEP: look for JMP/EAX, POPAD, PUSHAD, tail jump
# 2. Dump process memory (gdb: dump memory, or `gcore`, or `procdump` via Frida)
# 3. Rebuild imports (ImpREC, Scylla, or manual)
# 4. Fix entry point, analyze dump
```

---

## F. Tools and Technologies

| Tool | Purpose | Category | Official Link |
|------|---------|----------|---------------|
| **Ghidra** | NSA RE suite: disassembler, decompiler, scripting (Java/Python), version tracking | Static Analysis | https://ghidra-sre.org/ |
| **IDA Free / Pro** | Industry standard: disassembler, decompiler (Hex-Rays), Python API, debugger | Static Analysis | https://hex-rays.com/ida-free/ |
| **Binary Ninja** | Modern RE platform: IL (LLIL/MLIL/HLIL), Python API, headless, free demo | Static Analysis | https://binary.ninja/ |
| **Radare2 / Cutter** | Free RE framework: CLI, scripting (r2pipe), debugger, bindiff, web UI | Static Analysis | https://radare.org/ |
| **GDB + pwndbg / GEF** | Dynamic debugging: breakpoints, memory, registers, heap/stack viz | Dynamic Analysis | https://github.com/pwndbg/pwndbg |
| **x64dbg / x32dbg** | Windows debugger (GUI), similar to OllyDbg/Immunity | Dynamic Analysis | https://x64dbg.com/ |
| **WinDbg / KD** | Windows kernel/user debugging, scripting (JS/NATIVE), time-travel | Dynamic Analysis | https://docs.microsoft.com/en-us/windows-hardware/drivers/debugger/ |
| **Frida** | Dynamic instrumentation: hook, trace, modify (Android, iOS, Linux, Windows, macOS) | Dynamic Analysis | https://frida.re/ |
| **objection** | Frida-based runtime exploration (Android/iOS) — no root needed for some | Mobile Dynamic | https://github.com/sensepost/objection |
| **JADX** | Dex to Java decompiler (GUI + CLI), best for Android APK | Mobile Static | https://github.com/skylot/jadx |
| **apktool** | APK decode/rebuild (resources, smali) | Mobile Static | https://ibotpeaches.github.io/Apktool/ |
| **class-dump / class-dump-dyld** | iOS/macOS Objective-C header generation | Mobile Static | https://github.com/nygard/class-dump |
| **Hopper Disassembler** | macOS/iOS RE (demo available), pseudo-code | Mobile Static | https://www.hopperapp.com/ |
| **angr** | Symbolic execution, binary analysis (Python) | Advanced | https://angr.io/ |
| **Triton** | Dynamic symbolic execution, taint analysis, AST | Advanced | https://triton.quarkslab.com/ |
| **Miasm** | RE framework: disasm, IR, symbolic exec, emulator | Advanced | https://github.com/cea-sec/miasm |
| **BinDiff / Diaphora** | Binary diffing (Ghidra/IDA plugins) | Diffing | https://www.zynamics.com/bindiff.html / https://github.com/joxeankoret/diaphora |
| **binwalk** | Firmware extraction, signature scanning | Firmware | https://github.com/ReFirmLabs/binwalk |
| **QEMU** | User-mode (`qemu-x86_64`) and system-mode emulation | Firmware/Emulation | https://www.qemu.org/ |
| **UPX** | Ultimate Packer for eXecutables (pack/unpack) | Packing | https://upx.github.io/ |
| **YARA** | Pattern matching for malware/file identification | General | https://github.com/VirusTotal/yara |
| **CAPA** | Capability detection (FLARE) — "what can this binary do?" | General | https://github.com/mandiant/capa |

---

## G. Practical Learning Path

### Beginner Exercises
1. **Ghidra/IDA Tutorials:** Official tutorials (Ghidra: "GhidraBasics", IDA: "IDA Pro Book" ch. 1-5)
2. **Crackmes.one** — Filter: "Beginner", "Linux", "x86/x64" — solve 20+ (start with 1-2 star)
3. **RE4B (Reverse Engineering for Beginners)** — Dennis Yurichev, free book: https://beginners.re/
4. **PicoCTF Reverse Engineering** — All beginner/intermediate challenges
5. **Microcorruption** — https://microcorruption.com/ (embedded RE, tutorial style)
6. **OverTheWire: Vortex** — Levels 0-8 (basic RE, debugging)

### Intermediate Exercises
1. **Crackmes.one** — 3-4 star, "Linux", "Windows", "Android" — focus on: anti-debug, packing, crypto algorithms, keygen
2. **Flare-On Challenges** — FireEye annual CTF (years 1-10 available with writeups) — progressive difficulty
3. **Google CTF / PlaidCTF / SECCON RE** — Past challenges with writeups
4. **Android RE:** `crackmes.one` Android, `Android Crackme` repos, `OWASP MSTG` crackmes
5. **Packing Practice:** UPX, `themida`/`vmp` (demo), custom packers from `crackmes.one` "packed" tag
6. **Dynamic Analysis:** Frida labs (https://github.com/frida/frida/tree/master/examples), `objection` on test apps

### Advanced Exercises
1. **Obfuscation:** 
   - `Tigress` / `OLLVM` (LLVM obfuscator) protected binaries
   - Control flow flattening challenges (Flare-On, `crackmes.one` "obfuscated")
   - Devirtualization: `VMProtect`/`Themida` demos, custom VM challenges
2. **Symbolic Execution:** 
   - `angr` CTF challenges (https://github.com/angr/angr-ctf)
   - `angr` documentation examples (symbolic input, constraint solving)
3. **Firmware/Embedded:**
   - `binwalk` extraction → QEMU emulation → RE on MIPS/ARM/PPC
   - Router/iot firmware (D-Link, Netgear, Huawei — `EMBA` framework)
4. **Binary Diffing:** Patch Tuesday analysis, CVE reproduction via diffing
5. **Competition:** Flare-On (finals), Google CTF RE, DEF CON Quals RE, REcon CTF

---

## H. Common Challenge Patterns

| Pattern | Recognition | Approach |
|---------|-------------|----------|
| **Simple String Compare** | `strcmp(input, "flag{...}")` or loop comparing bytes | Strings view → find flag directly; or trace input to compare |
| **XOR / Arithmetic Encoding** | Loop: `input[i] ^= key[i % keylen]` or `input[i] + const` | Extract key/constants from binary → reimplement decode in Python |
| **Custom Hash/Checksum** | Loop with multiply/add/xor/rotate, compare to constant | Recognize algorithm (CRC32, FNV, djb2, custom) → reverse or brute force |
| **Keygen / Serial Check** | `if (validate(serial))` — algorithmic validation | Reverse `validate()` → write keygen (generate valid serial) |
| **Anti-Debug Tricks** | `ptrace(PTRACE_TRACEME)`, `IsDebuggerPresent`, timing (RDTSC), `int 3` | Patch binary (NOP), GDB `set follow-fork-mode child`, Frida hook bypass |
| **Packed Binary** | Few imports, high entropy sections, entry in `.text` not `main` | `upx -d`; if custom: find OEP → dump → rebuild imports |
| **Control Flow Flattening** | Large dispatcher switch, state variable, opaque predicates | Pattern: identify dispatcher, map state → basic block, use script to restore CFG |
| **VM-Based Protection** | Interpreter loop, bytecode array, handler table | Identify VM entry, lift bytecode to IR, or pattern-match handlers to x86 |
| **Android: Java Logic** | `MainActivity.onCreate`, `onClick`, native libs (`System.loadLibrary`) | JADX decompile → trace Java → if native: RE `.so` with Ghidra |
| **Android: Native Library** | `libfoo.so` in `lib/arm64-v8a/`, JNI `Java_com_pkg_Class_func` | Ghidra load `.so`, find JNI_OnLoad, trace exported JNI functions |
| **iOS: Objective-C** | `objc_msgSend`, class names, selectors (`sel_registerName`) | class-dump → headers → Hopper/Ghidra → trace `[Class selector]` |
| **Firmware: Hidden Flag** | Flag in rootfs (`/etc/flag`, `/flag.txt`), kernel, bootloader | binwalk -e → search extracted fs; check kernel cmdline, initramfs |
| **License/DRM Check** | Hardware ID, date check, server validation, RSA/ECDSA verify | Reconstruct validation logic → patch check or generate valid license |

**Typical Mistakes:**
- Not running the binary first (behavior > static guesswork)
- Ignoring imports — `ltrace`/`strace` reveals library calls instantly
- Getting lost in assembly — use decompiler, rename aggressively, focus on data flow
- Not checking for packing/anti-debug early (wastes hours on obfuscated code)
- Forgetting dynamic analysis — Frida/GDB can solve in minutes what static takes hours
- Not scripting repetitive tasks (XREF following, string decryption, structure parsing)
- Ignoring compiler artifacts (stack cookies, prologue/epilogue, TLS callbacks)
- Not documenting findings — RE is iterative; notes save re-work

---

## I. Skills and Competencies

After completing this category, a learner should demonstrate:

- **Static Analysis:** Efficiently navigate Ghidra/IDA, decompile, rename, type, cross-reference
- **Assembly Fluency:** Read x86/x64/ARM64, recognize patterns, understand calling conventions
- **Dynamic Analysis:** Debug with GDB/x64dbg, instrument with Frida, trace execution, modify runtime
- **Anti-Analysis Bypass:** Identify and neutralize common anti-debug, anti-VM, packing techniques
- **Algorithm Reconstruction:** Reverse crypto, encoding, validation, keygen logic → reimplement in Python
- **Automation:** Script Ghidra/IDA/Frida/angr for repetitive or complex analysis tasks
- **Multi-Platform:** Comfortable with ELF, PE, APK, Mach-O, firmware, bytecode (.pyc, .class, .NET)
- **Documentation:** Clear writeups with addresses, pseudo-code, scripts, and reasoning

---

## J. Further Reading

### Foundational Books
- *Practical Reverse Engineering* — Bruce Dang, Alexandre Gazet, Elias Bachaalany
- *The IDA Pro Book, 2nd Ed.* — Chris Eagle
- *Reversing: Secrets of Reverse Engineering* — Eldad Eilam
- *Reverse Engineering for Beginners (RE4B)* — Dennis Yurichev (free: https://beginners.re/)
- *Computer Systems: A Programmer's Perspective (CSAPP)* — Bryant & O'Hallaron (assembly, linking, memory)

### Assembly & Architecture
- **Intel 64 and IA-32 Architectures Software Developer's Manual** — Vol 1 & 2 (instruction set reference)
- **ARM Architecture Reference Manual** — ARMv8-A (AArch64)
- **x86 Assembly Guide** — https://cs.brown.edu/courses/cs033/docs/guides/x86_64.html

### Tool Documentation
- **Ghidra Class Documentation** — https://ghidra-sre.org/ (API docs, scripting guide)
- **IDA Pro SDK / Python API** — https://hex-rays.com/products/ida/support/idapython_docs/
- **Binary Ninja API** — https://api.binary.ninja/
- **Frida Docs** — https://frida.re/docs/home/
- **angr Docs** — https://docs.angr.io/
- **Radare2 Book** — https://radare.gitbook.io/radare2book/

### Practice Platforms
- **crackmes.one** — https://crackmes.one/ (thousands, rated, with solutions)
- **Flare-On** — https://www.flare-on.com/ (annual, writeups available)
- **Microcorruption** — https://microcorruption.com/
- **RE4B Exercises** — https://beginners.re/ (book exercises)
- **CTFtime.org** — https://ctftime.org/ (search "reverse" or "reversing")
- **Malware Analysis** — `malware-traffic-analysis.net`, `theZoo`, `MalwareBazaar`

### Advanced Topics
- **Obfuscation:** "The Tigress C Diversifier/Obfuscator", "Obfuscator-LLVM", "Control Flow Flattening" papers
- **Symbolic Execution:** "angr: A Binary Analysis Platform" (Shoshitaishvili et al.), "All You Ever Wanted to Know About Dynamic Taint Analysis"
- **Devirtualization:** "Devirtualizing VMProtect", "Breaking VMProtect" (conference talks)
- **Binary Diffing:** "BinDiff: Graph Matching for Binary Comparison", Diaphora papers
- **Firmware:** "EMBA: Embedded Analyzer", "Firmadyne", "Avatar²" (emulation frameworks)