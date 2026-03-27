<template>
  <AppSpinner v-if="loading" />

  <div v-else-if="error">
    <p>{{ error }}</p>
  </div>

  <div v-else>
    <PetList :pets="pets" />
  </div>
</template>

<script>
import { ref, onMounted } from "vue";
import AppSpinner from "../components/AppSpinner.vue";
import PetList from "../components/PetList.vue";
import service from "../services/service";

export default {
  components: { PetList, AppSpinner },

  setup() {
    const loading = ref(false);
    const pets = ref([]);
    const error = ref("");

    const fetchPets = async () => {
      try {
        loading.value = true;
        const response = await service.get("pets/");
        pets.value = response.data;
      } catch (e) {
        error.value = "Error fetching pets";
      } finally {
        loading.value = false;
      }
    };

    onMounted(fetchPets);

    return { loading, pets, error };
  },
};
</script>