<template>
  <div
    class="bg-white rounded-2xl shadow-md p-5 hover:shadow-xl hover:-translate-y-1 transition duration-300"
  >
    <!-- Header -->
    <div class="flex items-center justify-between">
      <h2 class="text-lg font-semibold text-gray-800">
        {{ pet.name }}
      </h2>

      <span
        class="text-xs font-medium px-2 py-1 rounded-full bg-blue-100 text-blue-600"
      >
        {{ pet.species }}
      </span>
    </div>

    <!-- Body -->
    <div class="mt-4 space-y-2 text-sm text-gray-600">
      <p>🎂 Born: {{ pet.birth_date }}</p>
      <p>🛡 Coverage:</p>
      <p class="text-gray-500 text-xs">
        {{ pet.coverage_start }} → {{ pet.coverage_end }}
      </p>
    </div>

    <!-- Footer -->
    <div class="mt-5">
      <button
        class="w-full bg-gray-900 text-white py-2 rounded-xl text-sm hover:bg-gray-800 transition"
      >
        View Details
      </button>
    </div>
  </div>
</template>

<script>
export default {
  props: ["pet"],
};
</script>