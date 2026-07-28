<script setup>
const trek = "Everest Base Camp";
const fee = 25000;
const slots = 15;
</script>

<template>
  <p>Trek:{{ trek }}</p>
  <p>Fee:{{ fee }}</p>
  <p>Remaining slots:{{ slots }}</p>
  <p>Double Fee:{{ 2 * fee }}</p>
</template>
