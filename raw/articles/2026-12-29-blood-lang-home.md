---
title: 'Blood: a stupidly fast language for building anything'
url: https://blood-lang.org/
fetched: 2026-12-29
---

Blood: a stupidly fast language for building anything
changelog122
Blood: a stupidly fast language for building anything
a stupidly fast language for building anything.memory-safe with typed effects and built-in verification.no garbage collector. includes a native UI library.
early pre-alpha. cryptography and TLS are unaudited. do not use them in production.
agentterminal
Set up Blood from https://github.com/anomalyco/blood and read its skill.copy
curl -fsSL https://blood-lang.org/install.sh | sh
export PATH="$HOME/.blood/bin:$PATH"
blood new hello && cd hello && blood test && blood runcopy
Star on GitHub17,382Discord 
really fast
2.37× faster than ripgrep at a regex search through a 50 MB log.
2.37× faster than ripgrep at a regex search through a 50 MB log.
15× faster than jq at filtering a 15 MB JSON file.
1.42× faster than simdjson on the gsoc JSON stream.
1.38× faster than libdeflate at level 6. the file is 1.1% smaller.
1.40× faster than fast_float at parsing map coordinates with identical results.
1.23× faster than libjpeg-turbo at decoding a 4K JPEG with identical pixels.
1.36× smaller than Rust. one WebAssembly module with six workloads, after gzip.
full results 
greptoolsJSONzlibfloatsimagessize
searchBloodripgrep 14 (100%)Bloodripgrep 14
50 MB log, regex50 MB log, regex50 MB log, regex2.37× faster36.3 ms86.2 ms
source code, wordssource code, wordssource code, words2.09× faster34.8 ms72.7 ms
whole folder, countwhole folder, countwhole folder, count1.49× faster14.1 ms21.0 ms
50 MB log, regex50 MB log, regex50 MB log, regex2.37× faster36.3 ms86.2 ms
50 MB log, regex50 MB log, regex50 MB log, regex2.37× faster36.3 ms86.2 ms
50 MB log, regex50 MB log, regex50 MB log, regex2.37× faster36.3 ms86.2 ms
full results
metaprogramming
@derive calls a Blood function to generate code at compile time.
JSONCLISoAHTTP
a moon observation as JSON. click a crater to add or remove its name.
a command with two flags. change the moons or the rings.
stars stored as x and y columns. drag a star.
a URL for each star chart. spaces become %20. drag the globe.
crater: .Some("Herschel")Arthur")Merlin").None
{"target": "Mimas",
"crater": "Herschel""Arthur""Merlin"
}
$ orbit -n 3 --rings
moons−3+
ringsfalsetrue
Star { x: 216484190235, y: 109257322105 }
stars.x
stars.y
211096425847319022235105
Ursa MajorLyraOrion
url.chart("Ursa Major")Lyra")Orion")
/charts/Ursa%20MajorLyraOrion
@derive(std.Json)struct Observation {    @std.Json(rename: "target")    name: str,    @std.Json(omit_empty: true)    crater: Option<str>,}
@derive(Copy, cli.Command)struct Orbit {    @cli.Command(short: "n")    moons: u64 = 1,    @cli.Command(short: "r")    rings: bool = false,}
@derive(Copy, std.SoA)struct Star { x: u8, y: u8 }
@derive(http.Api)pub service Sky {    @http.get(path: "/charts/{name}")    fn chart(name: str) -> str}
model checking
the checker explores the states a model can reach. if a rule breaks, it shows the shortest path there.
bugfixed
replay
an airlock. its doors must never both be open. compare the two versions.
inner: openouter: open
both open both checks ran before either door opened. both doors open in 4 steps.
test "both doors must never be open together" {    let lock = Airlock { interlock: falsetrue }    let model = verify.spec<Airlock, State, Action>(lock)    let report = model.try_explore(.{ name: "airlock" })    assert report.verdict is verify.Proof.Proved { .. }}
native ui
build native apps in Blood. the same code runs on macOS, Linux and in the browser.
pkg/ui 
browsermacOSLinux
a drum machine. tap a drum.
match s.os {  .Web => web(mut v, s, p)  .Mac => mac(mut v, s, wide, p)  .Linux => linux(mut v, s, p)}pub fn on(mut s: State, move msg: Msg,  mut cmds: ui.Cmds<Msg>) {  match msg {    .Toggle(i) => {      let bit = 1u8 << (i % 8u64).to_u8()      s.rows[s.beat][i / 8u64] ^= bit      s.tapped = i; s.tap = 0u64      stir(mut s, mut cmds)    }    .Load(i) => s.beat = i    .Tempo(bpm) => s.bpm =      std.num.clamp<u64>(bpm, 60u64, 180u64)    .Play => {      s.playing = !s.playing; s.gen += 1u64      if s.playing && !s.dancing {        cmds.after(beat_of(s.bpm), .Tick(s.gen))      }    }    .Tick(g) => if s.playing && g == s.gen {      let next = (s.step + 1u64) % 8u64      strike(mut s, next, mut cmds)      cmds.after(beat_of(s.bpm), .Tick(g))    }    .Frame => {      if s.age < REST { s.age += 1u64 }      if s.tap < REST { s.tap += 1u64 }      s.moving = s.age < REST || s.tap < REST      if s.moving { cmds.after(FRAME, .Frame) }    }    .Host(h) => follow(mut s, h, mut cmds)  }}
property tests
tests run on random inputs. on failure, the runner looks for a smaller input that still fails.
failureminimal repro
play
a bank vault. a locked balance must never decrease. press play.
case 6 failed
fn apply(mut v: Vault, action: Action) {    match action {        .Deposit(n) => { if !v.locked { v.balance += n.to_u64() } }        .Withdraw(n) => {missing lock check            let n = n.to_u64()            if v.balance >= n { v.balance -= n }        }        .Lock => { v.locked = true }    }}test "a locked balance never decreases" (seed: u64, mut random: std.Tape) {    let v = Vault { balance: 0, locked: false }    for _ in 0..random.pick(10) {        let before = v        apply(mut v, random.draw<Action>())        if !before.locked { continue }        assert v.balance >= before.balanceassertion_failed: 81 < 104    }}
effects
needs lists the services a function uses.
provide chooses which ones it gets, so a test can replace them.
maintestwrite error
save_note uses a clock and a file system. compare main with the tests.
fn save_note(path: str, body: [u8]) -> u64    needs { std.sys.Fs, std.sys.Clock }    fails { std.sys.IoError } {    let ts = std.sys.Clock.now()    std.sys.Fs.write_atomic(path, body)?    ts}
save_note writes “hi” to disk and returns the current time.
the file stays in memory. the clock always returns 0.
the second write fails with an I/O error. the file still contains “first”.
system clockClock.Live
fixed clockClock.Fixed
diskSystemFs
in memoryMemFs
simulatedSimFs
pub fn main()    needs { std.sys.Fs, std.sys.Clock }    fails { std.sys.IoError } {    let _ = save_note("a.txt", b"hi")?}
test "save a note" {    provide { std.sys.MemFs, std.sys.Clock.Fixed } {        assert save_note("/a.txt", b"hi")? == 0    }}
test "a failed save keeps the original note" {    provide {        std.sim.SimDisk, std.sys.SimFs,        std.sys.Clock.Fixed    } {        std.sys.Fs.write("/note", b"first")?        std.sim.Disk.faults(.{ eio_at: 2, space: 0 })        let saved = try save_note("/note", b"second")        assert saved is .Err        assert std.sys.Fs.read_text("/note")? == "first"    }}
incremental compilation
when only the body changes, Blood reuses type checks for callers. affected tests rerun.
when the signature changes, Blood rechecks direct callers. affected tests rerun.
edit bodychange signature
an online order. click a function to edit it.
subtotal · type checks reused · rerun test_receipt, test_shipping
price · type checks reused · rerun test_receipt, test_shipping, test_price_tag
price · recheck subtotal, price_tag · rerun test_receipt, test_shipping, test_price_tag
subtotal · type checks reused · rerun test_receipt, test_shipping
subtotal · recheck with_tax, shipping · rerun test_receipt, test_shipping
price_tag · no other functions · rerun test_price_tag
price_tag · no other functions · rerun test_price_tag
with_tax · type checks reused · rerun test_receipt
with_tax · recheck receipt · rerun test_receipt
shipping · type checks reused · rerun test_receipt, test_shipping
shipping · recheck receipt · rerun test_receipt, test_shipping
receipt · no other functions · rerun test_receipt
receipt · no other functions · rerun test_receipt
fn price(qty: u64) -> u64 {-
    if qty >= 10 { 20 } else { 25 }+
    if qty >= 10 { 18 } else { 25 } 
}
-
fn price(qty: u64) -> u64 {-
    if qty >= 10 { 20 } else { 25 }+
fn price(qty: u64, bulk_at: u64 = 10) -> u64 {+
    if qty >= bulk_at { 20 } else { 25 } 
}
fn subtotal(qty: u64) -> u64 {-
    price(qty) * qty+
    price(qty) * qty * 9 / 10 
}
-
fn subtotal(qty: u64) -> u64 {-
    price(qty) * qty+
fn subtotal(qty: u64, pct_off: u64 = 0) -> u64 {+
    price(qty) * qty * (100 - pct_off) / 100 
}
fn price_tag(qty: u64) -> str {-
    "${price(qty)} USD each"+
    "${price(qty)} USD / item" 
}
-
fn price_tag(qty: u64) -> str {-
    "${price(qty)} USD each"+
fn price_tag(qty: u64, currency: str = "USD") -> str {+
    "${price(qty)} ${currency} each" 
}
fn with_tax(qty: u64) -> u64 {-
    subtotal(qty) * 108 / 100+
    subtotal(qty) * 110 / 100 
}
-
fn with_tax(qty: u64) -> u64 {-
    subtotal(qty) * 108 / 100+
fn with_tax(qty: u64, rate: u64 = 8) -> u64 {+
    subtotal(qty) * (100 + rate) / 100 
}
fn shipping(qty: u64) -> u64 {-
    if subtotal(qty) >= 50 { 0 } else { 8 }+
    if subtotal(qty) >= 75 { 0 } else { 8 } 
}
-
fn shipping(qty: u64) -> u64 {-
    if subtotal(qty) >= 50 { 0 } else { 8 }+
fn shipping(qty: u64, free_at: u64 = 50) -> u64 {+
    if subtotal(qty) >= free_at { 0 } else { 8 } 
}
fn receipt(qty: u64) -> str {-
    "total: ${with_tax(qty) + shipping(qty)} USD"+
    "due: ${with_tax(qty) + shipping(qty)} USD" 
}
-
fn receipt(qty: u64) -> str {-
    "total: ${with_tax(qty) + shipping(qty)} USD"+
fn receipt(qty: u64, label: str = "total") -> str {+
    "${label}: ${with_tax(qty) + shipping(qty)} USD" 
}
refinement types
where limits the values a type accepts. the compiler rejects a literal outside the limit.
.check validates input at runtime.
Month accepts 1 through 12. drag the slider.
012345678910111213012345678910111213
novalid monthsno
quarter(13)does not compile
type Month = u8 where self >= 1 && self <= 12
fn quarter(m: Month) -> str {
    match m {
        1 | 2 | 3 => "Q1"
        4 | 5 | 6 => "Q2"
        7 | 8 | 9 => "Q3"
        10 | 11 | 12 => "Q4"
    }
}
WebAssembly
Blood compiles to WebAssembly, so it can run in a browser.
a fluid simulation written in Blood. WebGL2 draws it. click to splash it, hold to pull it.
2,048 particles
fn move_fluid(
    mut drops: [Particle],
    hand: Hand, time: f32, dt: f32,
) {
    let radius = reach(drops.len())
    let n = SPRAY
    share_momentum(mut drops[..n], radius)
    share_momentum(mut drops[n..], radius)
    orbit(mut drops[..n], time)
    drift(mut drops, hand, time, dt)
}
no lifetime annotations
the compiler checks that a borrowed view can’t outlive the value it borrows.
borrowmove too soon
swap ↕
longer returns a view of the longer string. swap the inputs.
xysunorbitview of x5 bytesno copybestwould dangleBlood
fn longer(x: str, y: str) -> view str {    if x.len() >= y.len() { x } else { y }}
RUST
fn longer<'a>(x: &'a str, y: &'a str) -> &'a str {
    if x.len() >= y.len() { x } else { y }
}
let name = "orbit"let best = longer(name, "sun")let _ = move nameassert best.len() == 5
error: cannot mutate or move `name` while view `best` borrows it
concurrency
run tasks together, or race them and cancel the rest.
a scope waits for every task to finish, including cleanup after cancellation.
allracerace_okscope
four requests for the same file. pick a mode to run them.
all four requests must succeed. eu fails, cancelling west and asia.
race takes the first result, including errors. east finishes first.
race_ok takes the first success. east fails, then eu succeeds.
up to two requests run at once. all four succeed.
cancel at 28 ms · return at 34 ms.0 ms · all four start16 ms · eu fails, cleaning up20 ms · west and asia cancelledcancel at 20 ms · return at 26 ms.14 ms · east wins, others cancelledcancel at 14 ms · return at 20 ms.10 ms · east fails, still waiting28 ms · eu wins, others cancelledcancel at 28 ms · return at 34 ms.0 ms · two start, two queued14 ms · eu finishes, west starts32 ms · west finishes, asia startsreturn at 56 ms.
let (a, b, c, d) = all {hit = race {hit = race_ok {    fetch(.East)?,    fetch(.Eu)?,    fetch(.West)?,    fetch(.Asia)?,}raises .Down(.Eu)returns .Eastreturns .Eu
scope(max_concurrency = 2) {    let a = fork { fetch(.East)? }    let b = fork { fetch(.Eu)? }    let c = fork { fetch(.West)? }    let d = fork { fetch(.Asia)? }    (a.join(), b.join(), c.join(), d.join())}returns all four
zero unsafe
safe code can load 32 bytes at once. the length check in the loop lets the compiler remove the extra bounds check in release builds.
find b in this text. click a byte or drag the window past the end.
replay
32 bytes at once
the·loop·compares·32·bytes·at·a·time,·then·checks·the·remaining·bytes.
then 1 byte
end
found 2. all reads stayed in bounds.
BloodcompiledRust
the loop condition shows the compiler that load stays in bounds.
fn has_byte(data: [u8], b: u8) -> bool {    let needle = std.simd.u8x32.splat(b)    let pos: u64 = 0    while pos + 32 <= data.len() {        let block = std.simd.u8x32.load(data, pos)        if (block == needle).any() { return true }        pos += 32    }    data[pos..].any { byte => byte == b }}
Blood compiles has_byte to this x86-64 loop. it checks the length once per 32 bytes.
loop:
    mov       rdx, rcx
    add       rcx, 32
    cmp       rcx, rbxloop condition
    ja        tail
    vpcmpeqb  ymm1, ymm0, [rdi+rdx]32 bytes
    vpmovmskb edx, ymm1
    test      edx, edx
    je        loop
the same search in Rust. its AVX2 load takes a raw pointer, so it needs unsafe. data.contains(&b) is a safe alternative.
use std::arch::x86_64::*;
#[target_feature(enable = "avx2")]
fn has_byte(data: &[u8], b: u8) -> bool {
    let needle = _mm256_set1_epi8(b as i8);
    let (blocks, tail) = data.as_chunks::<32>();
    for block in blocks {
        // SAFETY: block contains exactly 32 bytes.
        let v = unsafe { _mm256_loadu_si256(block.as_ptr().cast()) };
        let hits = _mm256_cmpeq_epi8(v, needle);
        if _mm256_movemask_epi8(hits) != 0 { return true; }
    }
    tail.contains(&b)
}
©2026 anomaly · changelog · github · discord · llms.txt
