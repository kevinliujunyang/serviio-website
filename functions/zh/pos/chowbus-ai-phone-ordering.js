import { retiredPage } from "../../_shared/retired-page.js";

export function onRequest() {
  return retiredPage(
    "zh-CN",
    "页面已下线 | Serviio",
    '此页面已下线。请查看《<a href="/zh/chinese-restaurant-phone-answering-service/">中餐馆电话代接指南</a>》。',
  );
}
