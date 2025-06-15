<script setup>
defineProps({
  label: String,
  modelValue: String,
  placeholder: String,
  type: {
    type: String,
    default: 'text'
  }
})

const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <!-- <div class="mb-4">
    <label class="block text-sm font-medium text-gray-700 mb-1">
      {{ label }}
    </label>
    <input
      :type="type"
      :value="modelValue"
      :placeholder="placeholder"
      @input="event => emit('update:modelValue', event.target.value)"
      class="w-full border rounded-lg px-3 py-2 shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
    />
  </div> -->
  
  
  <div class="sm:col-span-3">
    <label  class="block text-sm/6 font-medium text-gray-900">{{ label }}</label>
    <div class="mt-2">
      <input 
      :type="type"
      :value="modelValue"
      :placeholder="placeholder"
      @input="event => emit('update:modelValue', event.target.value)" 
      class="block w-full rounded-md bg-white px-3 py-1.5 text-base text-gray-900 outline-1 -outline-offset-1 outline-gray-300 placeholder:text-gray-400 focus:outline-2 focus:-outline-offset-2 focus:outline-indigo-600 sm:text-sm/6" />
    </div>
  </div>

</template>
