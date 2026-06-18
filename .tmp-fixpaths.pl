#!/usr/bin/perl
# Normalize bare wiki paths -> JARVIS/wiki/... without double-prefixing
# the already-correct JARVIS/wiki/... references. Sentinel-swap approach.
use strict; use warnings;
local $/; my $s = <>;
my $orig = $s;
# 1. protect already-correct refs
$s =~ s{JARVIS/wiki/}{\x00}g;
# 2. promote bare refs
$s =~ s{(?:\./)?wiki/raw/agents}{JARVIS/wiki/raw/agents}g;
$s =~ s{(?:\./)?wiki/pages}{JARVIS/wiki/pages}g;
$s =~ s{(?:\./)?wiki/raw/web}{JARVIS/wiki/raw/web}g;
$s =~ s{(?:\./)?wiki/raw/assets}{JARVIS/wiki/raw/assets}g;
# 3. restore protected
$s =~ s{\x00}{JARVIS/wiki/}g;
print $s;
print STDERR ($s ne $orig ? "CHANGED\n" : "unchanged\n");
