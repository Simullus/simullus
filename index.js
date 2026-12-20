#!/usr/bin/env node
"use strict";

function info() {
  return {
    package: "simullus",
    version: "0.0.1",
    vendor: "Simullus, Inc. (Delaware C-Corp, San Francisco, CA)",
    website: "https://www.simullus.com",
    benchmarks: "https://simullus.dev/en/",
    contact: "jerry@simullus.com"
  };
}

if (require.main === module) {
  console.log("Simullus On-Premises Thermal Calibration & OOD Reliability Runtime (v0.0.1)");
  console.log("Simullus, Inc. — https://www.simullus.com | Contact: jerry@simullus.com");
}

module.exports = { info };
