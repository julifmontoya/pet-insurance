<template>
  <div class="min-h-screen bg-gray-100 py-10">
    <div class="max-w-5xl mx-auto px-6">
      
      <h1 class="text-4xl font-bold mb-8 text-gray-800">
        🐾 Pets
      </h1>

      <div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
        <PetCard
          v-for="pet in pets"
          :key="pet.id"
          :pet="pet"
        />
      </div>

    </div>
  </div>
</template>

<script>
import PetCard from "./PetCard.vue";

export default {
  components: { PetCard },
  props: ["pets"],
};
</script>