import { retiredPage } from "../_shared/retired-page.js";

export function onRequest() {
  return retiredPage(
    "en",
    "Page retired | Serviio",
    'This page has been retired. Read our <a href="/chinese-restaurant-phone-answering-service/">guide to phone answering for Chinese restaurants</a>.',
  );
}
