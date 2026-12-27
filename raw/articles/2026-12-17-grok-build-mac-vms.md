---
title: "Grok Build adds Mac VMs and Android emulator support"
type: article
publisher: "SpaceXSI"
url: https://grok.com/news/grok-build-adds-mac-vms
published: 2026-12-17
---

Grok BuildNews17 Dec 2026 · 2 min

# Grok Build adds Mac VMs and Android emulator support

Build for any mobile platform with Cloud Agents.

Cloud Agents in Grok Build just got two big upgrades. On macOS (now in beta), agents get their own virtual machines and can handle iOS development end to end. On Linux, Cloud Agents now get nested virtualization which lets them run the Android emulator and other virtualized environments.

For mobile developers, that means one prompt to a Grok Build Project can kick off a fleet of Cloud Agents across macOS, Linux, and Windows machines, all working in parallel. Your iOS and Android work comes back built, tested, and ready for review.

### Cloud Agents now on macOS

We've added MacOS virtual machines, in beta, so Cloud Agents can build iOS apps and take on native Mac development. Each VM comes with Xcode and the iOS Simulator preinstalled, and Simulator runs need no Apple account or signing. The agent builds your app, tests its changes in the Simulator, and comes back with screenshots and recordings that make the pull request quick to review and merge.

0:00 / 0:00

The same environment handles the rest of Apple's platforms too, so your iPadOS and watchOS apps can ship alongside your iOS work.

### Android development with Linux cloud agents

Starting today, run full Android emulators directly in your Linux cloud environments. This new product capability enables you to build Android apps, reproduce bugs in the emulator with computer use, and verify fixes before opening a pull request. Now, include screenshots and videos in every pull request to your Android apps.

0:00 / 0:00

Recorded by Grok Build: Android emulator running inside a Linux Cloud Agent VM.

This product capability is enabled by supporting nested virtualization on Linux machines, which supports running the Android emulator with full hardware acceleration.

Nested virtualization also works for other tools that need their own virtual machine, like QEMU, Firecracker microVMs, and Kata Containers.

### Ship to every device from a single prompt

With Cloud Agents on every major operating system, your phone or a Slack thread can kick off work that used to require several machines. Start a Project from your phone, and its coordinator agent plans the work and spreads it across Cloud Agents on macOS, Linux, and Windows. By the time you're back at your laptop, you have pull requests to review, with screenshots and recordings of each change running in the emulator.

Build express checkout across

iOS, Android, and Windows

Cloud Agents

macOSXcode + Simulator

LinuxAndroid Emulator

WindowsWindows App

Build express checkout across

iOS, Android, and Windows

Cloud Agents

macOSXcode + Simulator

LinuxAndroid Emulator

WindowsWindows App

Work can also start in the middle of a Slack thread or a Linear issue by mentioning @Build, or from a GitHub issue.

Shipping a feature across web and mobile used to take multiple machines and engineers. Now one device and a fleet of cloud agents can get it done.

### Get started

Mobile development in Grok Build is available to all users today, in beta. Choose macOS in the agent window for iOS, or turn on nested virtualization in your Linux environment for Android. The mobile development guide covers setup and the beta limits.
