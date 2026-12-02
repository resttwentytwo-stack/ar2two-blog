import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: ({ image }) => z.object({
    title: z.string(),
    description: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    keywords: z.array(z.string()).optional(),
    draft: z.boolean().default(false),
    // 相關文章：選填，寫其他文章的檔名代號（不含 .md），會優先排在文章下方「你可能也想看」
    related: z.array(z.string()).optional(),
    // 封面：三種比例都交給 Google（官方建議 1:1、4:3、16:9），alt 是照片說明
    cover: z
      .object({
        square: image(),
        standard: image(),
        wide: image(),
        alt: z.string(),
      })
      .optional(),
  }),
});

export const collections = { blog };
