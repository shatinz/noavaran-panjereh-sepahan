import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { revalidatePath } from 'next/cache';

export interface ServiceItem {
  id: string;
  slug: string;
  title: string;
  titleEn: string;
  summary: string;
  icon: string;
  image: string;
  /** Independent wide hero image for this service's detail page. */
  bannerImage?: string;
  features: string[];
  subcategories: { name: string; description: string }[];
  technicalSpecs: Record<string, string>;
}

export interface ProjectItem {
  id: string;
  title: string;
  titleEn?: string;
  titleAr?: string;
  category: string;
  client: string;
  location: string;
  image: string;
  images?: string[];
  description: string;
  year: string;
  employer?: string;
  employerEn?: string;
  employerAr?: string;
  executor?: string;
  executorEn?: string;
  executorAr?: string;
  systemsUsed: string[];
  // Optional per-language overrides entered in the admin panel. When empty the
  // site falls back to data/project-translations.json and then to the Persian text.
  locationEn?: string;
  locationAr?: string;
  descriptionEn?: string;
  descriptionAr?: string;
  yearEn?: string;
  yearAr?: string;
  systemsUsedEn?: string[];
  systemsUsedAr?: string[];
}

export interface CategoryItem {
  id: string;
  nameFa: string;
  nameEn: string;
  nameAr?: string;
}

export interface CategoriesData {
  projects: CategoryItem[];
  articles: CategoryItem[];
}

export interface ArticleItem {
  id: string;
  slug: string;
  title: string;
  category: string;
  date: string;
  author: string;
  image: string;
  images?: string[];
  excerpt: string;
  tags: string[];
  content: string;
  // Optional per-language versions entered in the admin panel. They take
  // priority over the built-in ARTICLE_TRANSLATIONS table.
  titleEn?: string;
  titleAr?: string;
  excerptEn?: string;
  excerptAr?: string;
  authorEn?: string;
  authorAr?: string;
  dateEn?: string;
  dateAr?: string;
  tagsEn?: string[];
  tagsAr?: string[];
  contentEn?: string;
  contentAr?: string;
}

export interface VideoItem {
  id: string;
  title: string;
  category: string;
  platform: 'aparat' | 'youtube' | 'direct';
  videoUrl: string;
  videoId?: string;
  duration?: string;
  thumbnail?: string;
  description: string;
  qrUrl?: string;
  qrImage?: string;
}

export interface MaterialItem {
  id: string;
  code: string;
  title: string;
  titleEn: string;
  category: string;
  categoryKey: 'thermal_hinged' | 'thermal_sliding' | 'normal_systems' | 'additional_systems';
  isThermalBreak: boolean;
  summary: string;
  image: string;
  qrImage: string;
  qrUrl: string;
  videoUrl: string;
  videoTitle: string;
  videoDuration: string;
  specs: {
    frameWidth: string;
    sashWidth: string;
    wallThickness: string;
    polyamideSize: string;
    glassThickness: string;
    thermalUf: string;
    appearance: string;
    cornerFixture: string;
    gaskets: string;
    hardware: string;
    openings: string;
  };
  features: string[];
}

export interface CompanyLocation {
  lat: number;
  lng: number;
  neshanUrl?: string;
  baladUrl?: string;
  googleMapsUrl?: string;
}

export interface CompanySettings {
  companyName: string;
  companyNameEn: string;
  brandSubtitle: string;
  brandSubtitleEn: string;
  establishedYear: number;
  factoryArea: string;
  nationalId?: string;
  registrationNumber?: string;
  postalCode?: string;
  officialCompanyAddress?: string;
  officialCompanyAddressEn?: string;
  phone: string;
  phoneLabel: string;
  directPhones: string[];
  factoryPhones: string[];
  mobile: string;
  secondaryMobile?: string;
  whatsapp: string;
  telegram: string;
  email: string;
  officeAddress: string;
  officeAddressEn: string;
  factoryAddress: string;
  factoryAddressEn: string;
  location?: CompanyLocation;
  lat?: number;
  lng?: number;
  neshanUrl?: string;
  baladUrl?: string;
  googleMapsUrl?: string;
  workingHours: string;
  stats?: {
    stat1Value?: string;
    stat1Label?: string;
    stat2Value?: string;
    stat2Label?: string;
    stat3Value?: string;
    stat3Label?: string;
  };
  socialLinks: {
    instagram: string;
    telegram: string;
    whatsapp: string;
    aparat: string;
    linkedin: string;
  };
}

const dataDir = path.join(process.cwd(), 'data');

// Content layout:
//   data/<name>.json                  seed content, tracked in git
//   data/runtime/content/<name>.json  copy written by the admin panel, git-ignored
// Reads prefer the runtime copy, so `git reset --hard` deploys no longer wipe
// admin edits. Articles/projects inherit only newly added seed gallery images
// when an older runtime record has no images field; all other runtime edits win.
// To push other seed changes into an edited collection, delete its runtime copy.
const contentDir = path.join(dataDir, 'runtime', 'content');

function readJsonFile<T>(filename: string, fallback: T): T {
  for (const dir of [contentDir, dataDir]) {
    try {
      const filePath = path.join(dir, filename);
      if (fs.existsSync(filePath)) {
        return JSON.parse(fs.readFileSync(filePath, 'utf-8')) as T;
      }
    } catch (error) {
      console.error(`Error reading ${filename} from ${dir}:`, error);
    }
  }
  return fallback;
}

function readSeedJsonFile<T>(filename: string, fallback: T): T {
  try {
    const filePath = path.join(dataDir, filename);
    if (fs.existsSync(filePath)) {
      return JSON.parse(fs.readFileSync(filePath, 'utf-8')) as T;
    }
  } catch (error) {
    console.error(`Error reading seed ${filename}:`, error);
  }
  return fallback;
}

// Runtime admin edits remain authoritative. Older project records used an
// empty images array as a schema placeholder, so inherit a non-empty seed
// gallery when runtime has no images; any non-empty runtime gallery wins.
function mergeMissingSeedImages<T extends { id?: string; slug?: string; images?: string[] }>(
  filename: string,
  records: T[]
): T[] {
  if (!fs.existsSync(path.join(contentDir, filename))) return records;

  const seed = readSeedJsonFile<T[]>(filename, []);
  const seedByIdOrSlug = new Map<string, T>();
  for (const item of seed) {
    if (item.id) seedByIdOrSlug.set(item.id, item);
    if (item.slug) seedByIdOrSlug.set(item.slug, item);
  }

  return records.map((item) => {
    if (Array.isArray(item.images) && item.images.length > 0) return item;
    const seedItem = (item.id && seedByIdOrSlug.get(item.id)) ||
      (item.slug && seedByIdOrSlug.get(item.slug));
    return seedItem && Array.isArray(seedItem.images) && seedItem.images.length > 0
      ? { ...seedItem, ...item, images: seedItem.images }
      : item;
  });
}

// Public pages are statically generated; purge them after content changes so
// admin edits show up without a rebuild (leads are private, so they skip this).
const PRIVATE_FILES = new Set(['consultations.json']);

function writeJsonFile<T>(filename: string, data: T): boolean {
  let tmpPath: string | null = null;
  try {
    fs.mkdirSync(contentDir, { recursive: true });
    const filePath = path.join(contentDir, filename);
    tmpPath = `${filePath}.${process.pid}.tmp`;
    fs.writeFileSync(tmpPath, JSON.stringify(data, null, 2), 'utf-8');
    fs.renameSync(tmpPath, filePath);
    tmpPath = null;
    if (!PRIVATE_FILES.has(filename)) {
      try {
        revalidatePath('/', 'layout');
      } catch {
        // not inside a request context (e.g. a script): nothing to purge
      }
    }
    return true;
  } catch (error) {
    if (tmpPath) {
      try {
        if (fs.existsSync(tmpPath)) fs.unlinkSync(tmpPath);
      } catch {
        // Preserve the original persistence error; a stale temp file is non-authoritative.
      }
    }
    console.error(`Error writing ${filename}:`, error);
    return false;
  }
}

// SERVICES
export async function getServices(): Promise<ServiceItem[]> {
  return readJsonFile<ServiceItem[]>('services.json', []);
}

export async function getServiceBySlug(slug: string): Promise<ServiceItem | null> {
  const services = await getServices();
  return services.find(s => s.slug === slug || s.id === slug) || null;
}

export async function createService(service: Omit<ServiceItem, 'id'> & { id?: string }): Promise<ServiceItem> {
  const list = await getServices();
  const rawTitle = typeof service.title === 'string' ? service.title.trim() : '';
  if (!rawTitle) {
    const err = new Error('عنوان خدمت الزامی است');
    (err as any).statusCode = 400;
    throw err;
  }

  const rawSlug = typeof service.slug === 'string' && service.slug.trim()
    ? service.slug.trim()
    : rawTitle;
  const slug = rawSlug.toLowerCase().replace(/\s+/g, '-');

  const rawId = typeof service.id === 'string' && service.id.trim() ? service.id.trim() : slug;
  const id = rawId || `serv-${Date.now()}`;

  // Check uniqueness of slug and id
  if (list.some(s => s.slug === slug || s.id === id || s.id === slug || s.slug === id)) {
    const err = new Error('اسلاگ یا شناسه خدمت تکراری است');
    (err as any).statusCode = 400;
    throw err;
  }

  const { featuresText: _ignoredFeaturesText, ...safeProps } = service as any;

  const newItem: ServiceItem = {
    ...safeProps,
    title: rawTitle,
    titleEn: typeof service.titleEn === 'string' ? service.titleEn.trim() : '',
    summary: typeof service.summary === 'string' ? service.summary.trim() : '',
    icon: typeof service.icon === 'string' ? service.icon.trim() : 'Maximize',
    image: typeof service.image === 'string' ? service.image.trim() : '',
    bannerImage: typeof service.bannerImage === 'string' ? service.bannerImage.trim() : '',
    features: Array.isArray(service.features) ? service.features.map(f => String(f).trim()).filter(Boolean) : [],
    subcategories: Array.isArray(service.subcategories) ? service.subcategories : [],
    technicalSpecs: service.technicalSpecs && typeof service.technicalSpecs === 'object' && !Array.isArray(service.technicalSpecs) ? service.technicalSpecs : {},
    id,
    slug,
  };
  list.push(newItem);
  if (!writeJsonFile('services.json', list)) {
    throw new Error('Could not persist service data');
  }
  return newItem;
}

export async function updateService(id: string, updates: Partial<ServiceItem>): Promise<ServiceItem | null> {
  if (!id || typeof id !== 'string') {
    const err = new Error('شناسه خدمت نامعتبر است');
    (err as any).statusCode = 400;
    throw err;
  }
  const list = await getServices();
  const index = list.findIndex(s => s.id === id || s.slug === id);
  if (index === -1) return null;

  const current = list[index];

  // Disallow changing id
  const { id: _ignoredId, featuresText: _ignoredFeaturesText, ...safeUpdates } = updates as any;

  // Validate title if provided
  if (safeUpdates.title !== undefined) {
    if (typeof safeUpdates.title !== 'string' || !safeUpdates.title.trim()) {
      const err = new Error('عنوان خدمت نامعتبر است');
      (err as any).statusCode = 400;
      throw err;
    }
    safeUpdates.title = safeUpdates.title.trim();
  }

  // Validate slug uniqueness and type if provided
  if (safeUpdates.slug !== undefined) {
    if (typeof safeUpdates.slug !== 'string' || !safeUpdates.slug.trim()) {
      const err = new Error('اسلاگ خدمت نامعتبر است');
      (err as any).statusCode = 400;
      throw err;
    }
    const normalizedSlug = safeUpdates.slug.trim().toLowerCase().replace(/\s+/g, '-');
    const conflict = list.some(s => s.id !== current.id && (s.slug === normalizedSlug || s.id === normalizedSlug));
    if (conflict) {
      const err = new Error('اسلاگ یا شناسه خدمت تکراری است');
      (err as any).statusCode = 400;
      throw err;
    }
    safeUpdates.slug = normalizedSlug;
  }

  if (safeUpdates.titleEn !== undefined) {
    safeUpdates.titleEn = typeof safeUpdates.titleEn === 'string' ? safeUpdates.titleEn.trim() : '';
  }
  if (safeUpdates.summary !== undefined) {
    safeUpdates.summary = typeof safeUpdates.summary === 'string' ? safeUpdates.summary.trim() : '';
  }
  if (safeUpdates.bannerImage !== undefined) {
    safeUpdates.bannerImage = typeof safeUpdates.bannerImage === 'string' ? safeUpdates.bannerImage.trim() : '';
  }
  if (safeUpdates.features !== undefined) {
    safeUpdates.features = Array.isArray(safeUpdates.features)
      ? safeUpdates.features.map((f: any) => String(f).trim()).filter(Boolean)
      : [];
  }
  if (safeUpdates.subcategories !== undefined) {
    safeUpdates.subcategories = Array.isArray(safeUpdates.subcategories) ? safeUpdates.subcategories : [];
  }
  if (safeUpdates.technicalSpecs !== undefined) {
    safeUpdates.technicalSpecs = safeUpdates.technicalSpecs && typeof safeUpdates.technicalSpecs === 'object' && !Array.isArray(safeUpdates.technicalSpecs) ? safeUpdates.technicalSpecs : {};
  }

  list[index] = { ...current, ...safeUpdates, id: current.id };
  if (!writeJsonFile('services.json', list)) {
    throw new Error('Could not persist service updates');
  }
  return list[index];
}

export async function deleteService(id: string): Promise<boolean> {
  if (!id || typeof id !== 'string') return false;
  const list = await getServices();
  const filtered = list.filter(s => s.id !== id && s.slug !== id);
  if (filtered.length === list.length) return false;
  if (!writeJsonFile('services.json', filtered)) {
    throw new Error('Could not persist service deletion');
  }
  return true;
}

export async function reorderServices(orderedIds: string[]): Promise<ServiceItem[]> {
  if (!Array.isArray(orderedIds) || orderedIds.length === 0 || !orderedIds.every(id => typeof id === 'string' && id.trim())) {
    const err = new Error('آرایه شناسه‌های مرتب‌سازی نامعتبر است');
    (err as any).statusCode = 400;
    throw err;
  }

  const list = await getServices();
  const byId = new Map(list.map((service) => [service.id, service]));
  const seenIds = new Set<string>();

  // Reordering is an explicit full permutation, not a partial move. Reject
  // duplicates, unknown IDs, and omitted services instead of silently
  // producing an order different from the admin's submitted order.
  for (const id of orderedIds) {
    if (!byId.has(id)) {
      const err = new Error(`شناسه خدمت ناشناخته است: ${id}`);
      (err as any).statusCode = 400;
      throw err;
    }
    if (seenIds.has(id)) {
      const err = new Error(`شناسه خدمت تکراری است: ${id}`);
      (err as any).statusCode = 400;
      throw err;
    }
    seenIds.add(id);
  }

  if (seenIds.size !== list.length) {
    const err = new Error('ترتیب جدید باید شامل تمام خدمات موجود باشد');
    (err as any).statusCode = 400;
    throw err;
  }

  const result = orderedIds.map((id) => byId.get(id)!);

  if (!writeJsonFile('services.json', result)) {
    throw new Error('Could not persist reordered services');
  }
  return result;
}

// PROJECTS
export async function getProjects(): Promise<ProjectItem[]> {
  const data = readJsonFile<ProjectItem[]>('projects.json', []);
  return mergeMissingSeedImages<ProjectItem>('projects.json', data);
}

export async function createProject(project: Omit<ProjectItem, 'id'>): Promise<ProjectItem> {
  const list = await getProjects();
  const newItem: ProjectItem = {
    ...project,
    id: `proj-${Date.now()}`
  };
  list.unshift(newItem);
  writeJsonFile('projects.json', list);
  return newItem;
}

export async function updateProject(id: string, updates: Partial<ProjectItem>): Promise<ProjectItem | null> {
  const list = await getProjects();
  const index = list.findIndex(p => p.id === id);
  if (index === -1) return null;
  list[index] = { ...list[index], ...updates };
  writeJsonFile('projects.json', list);
  return list[index];
}

export async function deleteProject(id: string): Promise<boolean> {
  const list = await getProjects();
  const filtered = list.filter(p => p.id !== id);
  if (filtered.length === list.length) return false;
  writeJsonFile('projects.json', filtered);
  return true;
}

// ARTICLES
function normalizeArticleSlug(value: string): string {
  let decoded = value;
  try {
    decoded = decodeURIComponent(value);
  } catch {
    // Keep literal percent characters when the value is not URI-encoded.
  }
  return decoded.normalize('NFC').trim();
}

function revalidateArticleRoutes(...slugs: Array<string | undefined>): void {
  try {
    revalidatePath('/articles');
    for (const slug of Array.from(new Set(slugs.filter((value): value is string => !!value)))) {
      revalidatePath('/articles/' + slug);
    }
  } catch (error) {
    // The file write remains authoritative; a later request will render fresh
    // because both article routes are force-dynamic.
    console.warn('Could not invalidate article routes:', error);
  }
}

export async function getArticles(): Promise<ArticleItem[]> {
  const data = readJsonFile<ArticleItem[]>('articles.json', []);
  return mergeMissingSeedImages<ArticleItem>('articles.json', data);
}

export async function getArticleBySlug(slug: string): Promise<ArticleItem | null> {
  const list = await getArticles();
  const requested = normalizeArticleSlug(slug);
  return list.find(a =>
    normalizeArticleSlug(a.slug) === requested || a.id === slug
  ) || null;
}

export async function createArticle(article: Omit<ArticleItem, 'id'>): Promise<ArticleItem> {
  const list = await getArticles();
  const newItem: ArticleItem = {
    ...article,
    slug: normalizeArticleSlug(article.slug),
    id: 'art-' + Date.now()
  };
  list.unshift(newItem);
  if (!writeJsonFile('articles.json', list)) {
    throw new Error('Could not persist article data');
  }
  revalidateArticleRoutes(newItem.slug);
  return newItem;
}

export async function updateArticle(id: string, updates: Partial<ArticleItem>): Promise<ArticleItem | null> {
  const list = await getArticles();
  const index = list.findIndex(a =>
    a.id === id || normalizeArticleSlug(a.slug) === normalizeArticleSlug(id)
  );
  if (index === -1) return null;
  const previousSlug = list[index].slug;
  list[index] = {
    ...list[index],
    ...updates,
    ...(updates.slug ? { slug: normalizeArticleSlug(updates.slug) } : {}),
  };
  if (!writeJsonFile('articles.json', list)) {
    throw new Error('Could not persist article data');
  }
  revalidateArticleRoutes(previousSlug, list[index].slug);
  return list[index];
}

export async function deleteArticle(id: string): Promise<boolean> {
  const list = await getArticles();
  const article = list.find(a =>
    a.id === id || normalizeArticleSlug(a.slug) === normalizeArticleSlug(id)
  );
  if (!article) return false;
  const filtered = list.filter(a => a.id !== article.id);
  if (!writeJsonFile('articles.json', filtered)) {
    throw new Error('Could not persist article data');
  }
  revalidateArticleRoutes(article.slug);
  return true;
}

// VIDEOS
export async function getVideos(): Promise<VideoItem[]> {
  const data = readJsonFile<VideoItem[]>('videos.json', []);
  return data;
}

export async function createVideo(video: Omit<VideoItem, 'id'>): Promise<VideoItem> {
  const list = await getVideos();
  const newItem: VideoItem = {
    ...video,
    id: `vid-${Date.now()}`
  };
  list.unshift(newItem);
  if (!writeJsonFile('videos.json', list)) {
    throw new Error('Could not persist video data');
  }
  return newItem;
}

export async function updateVideo(id: string, updates: Partial<VideoItem>): Promise<VideoItem | null> {
  const list = await getVideos();
  const index = list.findIndex(v => v.id === id);
  if (index === -1) return null;
  list[index] = { ...list[index], ...updates, id: list[index].id };
  if (!writeJsonFile('videos.json', list)) {
    throw new Error('Could not persist video updates');
  }
  return list[index];
}

export async function deleteVideo(id: string): Promise<boolean> {
  const list = await getVideos();
  const filtered = list.filter(v => v.id !== id);
  if (filtered.length === list.length) return false;
  if (!writeJsonFile('videos.json', filtered)) {
    throw new Error('Could not persist video deletion');
  }
  return true;
}

// SETTINGS
export async function getSettings(): Promise<CompanySettings> {
  const fallback: CompanySettings = {
    companyName: "نوآوران پنجره سپاهان",
    companyNameEn: "Noavaran Panjereh Sepahan",
    brandSubtitle: "طراحی، مهندسی محاسبات و تولید صنعتی نماهای مدرن شیشه‌ای و پنجره‌های دوجداره ترمال‌بریک",
    brandSubtitleEn: "Engineering, Manufacturing & Execution of Modern Architectural Facades & Thermal Break Windows",
    establishedYear: 1385,
    factoryArea: "۱۵۰۰ مترمربع",
    phone: "031-4144",
    phoneLabel: "خط ۴ رقمی: ۴۱۴۴-۰۳۱",
    directPhones: ["031-31313160", "031-31313150"],
    factoryPhones: ["031-33687561", "031-33687566"],
    mobile: "09139090673",
    whatsapp: "09139090673",
    telegram: "noavaranpanjereh",
    email: "info@noavaranpanjereh.com",
    officeAddress: "اصفهان، خیابان محتشم کاشانی، روبروی پست بانک مرکزی، ساختمان نوید، طبقه ۶",
    officeAddressEn: "6th Floor, Navid Building, Opposite Central Post Bank, Mohtasham Kashani St, Isfahan, Iran",
    factoryAddress: "اصفهان، خیابان امام خمینی، خیابان بسیج، کوچه ۱۳۵، کوچه فردوسی (بهار)، پلاک ۱۰۰",
    factoryAddressEn: "No. 100, Ferdowsi (Bahar) Alley, Alley 135, Basij St, Imam Khomeini St, Isfahan, Iran",
    location: {
      lat: 32.713257,
      lng: 51.574965,
      neshanUrl: "https://nshn.ir/957bZUiLNx9C5s",
      baladUrl: "https://balad.ir/location?latitude=32.713257&longitude=51.574965",
      googleMapsUrl: "https://www.google.com/maps/search/?api=1&query=32.713257,51.574965"
    },
    lat: 32.713257,
    lng: 51.574965,
    neshanUrl: "https://nshn.ir/957bZUiLNx9C5s",
    baladUrl: "https://balad.ir/location?latitude=32.713257&longitude=51.574965",
    googleMapsUrl: "https://www.google.com/maps/search/?api=1&query=32.713257,51.574965",
    workingHours: "شنبه تا چهارشنبه: ۸:۰۰ الی ۱۷:۰۰ | پنج‌شنبه‌ها: ۸:۰۰ الی ۱۳:۰۰",
    stats: {
      stat1Value: "+۳۰",
      stat1Label: "سال تجربه درخشان",
      stat2Value: "+۲۰۰۰",
      stat2Label: "پروژه اجرایی موفق",
      stat3Value: "۱۲۰۰",
      stat3Label: "مشتری راضی",
    },
    socialLinks: {
      instagram: "https://instagram.com/noavaran_panjereh_sepahan",
      telegram: "https://t.me/noavaranpanjereh",
      whatsapp: "https://wa.me/989139090673",
      aparat: "https://aparat.com/noavaranpanjereh",
      linkedin: "https://linkedin.com/company/noavaranpanjereh"
    }
  };
  const data = readJsonFile<CompanySettings>('settings.json', fallback);

  // Guarantee that default stats exist and legacy/stale stats cannot unintentionally override 1200 customers
  const defaultStats = {
    stat1Value: "+۳۰",
    stat1Label: "سال تجربه درخشان",
    stat2Value: "+۲۰۰۰",
    stat2Label: "پروژه اجرایی موفق",
    stat3Value: "۱۲۰۰",
    stat3Label: "مشتری راضی",
  };
  const mergedStats = { ...defaultStats, ...(data.stats || {}) };
  if (
    mergedStats.stat3Value === '+۲۵' ||
    mergedStats.stat3Value === '+25' ||
    (mergedStats.stat3Label && mergedStats.stat3Label.includes('دست اجرا'))
  ) {
    mergedStats.stat3Value = '۱۲۰۰';
    mergedStats.stat3Label = 'مشتری راضی';
  }
  data.stats = mergedStats;

  const defaultLocation: CompanyLocation = {
    lat: 32.713257,
    lng: 51.574965,
    neshanUrl: 'https://nshn.ir/957bZUiLNx9C5s',
    baladUrl: 'https://balad.ir/location?latitude=32.713257&longitude=51.574965',
    googleMapsUrl: 'https://www.google.com/maps/search/?api=1&query=32.713257,51.574965',
  };
  data.location = { ...defaultLocation, ...(data.location || {}) };
  if (data.lat === undefined) data.lat = data.location.lat;
  if (data.lng === undefined) data.lng = data.location.lng;
  if (!data.neshanUrl) data.neshanUrl = data.location.neshanUrl;
  if (!data.baladUrl) data.baladUrl = data.location.baladUrl;
  if (!data.googleMapsUrl) data.googleMapsUrl = data.location.googleMapsUrl;

  return data;
}

export async function updateSettings(updates: Partial<CompanySettings>): Promise<CompanySettings> {
  const current = await getSettings();
  const nextLocation = updates.location ? { ...updates.location } : (current.location ? { ...current.location } : undefined);
  if (updates.lat !== undefined && nextLocation) nextLocation.lat = updates.lat;
  if (updates.lng !== undefined && nextLocation) nextLocation.lng = updates.lng;
  if (updates.neshanUrl !== undefined && nextLocation) nextLocation.neshanUrl = updates.neshanUrl;
  if (updates.baladUrl !== undefined && nextLocation) nextLocation.baladUrl = updates.baladUrl;
  if (updates.googleMapsUrl !== undefined && nextLocation) nextLocation.googleMapsUrl = updates.googleMapsUrl;

  const updated: CompanySettings = {
    ...current,
    ...updates,
    location: nextLocation,
    lat: nextLocation?.lat ?? updates.lat ?? current.lat,
    lng: nextLocation?.lng ?? updates.lng ?? current.lng,
    neshanUrl: nextLocation?.neshanUrl ?? updates.neshanUrl ?? current.neshanUrl,
    baladUrl: nextLocation?.baladUrl ?? updates.baladUrl ?? current.baladUrl,
    googleMapsUrl: nextLocation?.googleMapsUrl ?? updates.googleMapsUrl ?? current.googleMapsUrl,
  };
  writeJsonFile('settings.json', updated);
  return updated;
}

// MATERIALS

export async function getMaterials(): Promise<MaterialItem[]> {
  const data = readJsonFile<MaterialItem[]>('materials.json', []);
  return data;
}

export async function getMaterialById(id: string): Promise<MaterialItem | null> {
  const list = await getMaterials();
  return list.find(m => m.id === id || m.code.toLowerCase() === id.toLowerCase()) || null;
}

export async function createMaterial(material: Omit<MaterialItem, 'id'> & { id?: string }): Promise<MaterialItem> {
  const list = await getMaterials();
  const generatedId = material.id || (material.code ? material.code.toLowerCase().replace(/[^a-z0-9]/g, '') : `mat-${Date.now()}`);
  const newItem: MaterialItem = {
    ...material,
    id: generatedId,
  };
  list.unshift(newItem);
  writeJsonFile('materials.json', list);
  return newItem;
}

export async function updateMaterial(id: string, updates: Partial<MaterialItem>): Promise<MaterialItem | null> {
  const list = await getMaterials();
  const index = list.findIndex(m => m.id === id || m.code.toLowerCase() === id.toLowerCase());
  if (index === -1) return null;
  list[index] = { ...list[index], ...updates };
  writeJsonFile('materials.json', list);
  return list[index];
}

export async function deleteMaterial(id: string): Promise<boolean> {
  const list = await getMaterials();
  const filtered = list.filter(m => m.id !== id && m.code.toLowerCase() !== id.toLowerCase());
  if (filtered.length === list.length) return false;
  writeJsonFile('materials.json', filtered);
  return true;
}

// ADMIN CREDENTIALS
// Stored hashed (scrypt) in data/runtime/ which is git-ignored, so deploys
// (`git reset --hard`) never reset or leak the password.
//
// Default seed password is 'noavaran2026' with mustChangePassword: true.
// The admin must change both username and password upon first login.
// ADMIN_PASSWORD environment variable may optionally override the initial seed value.
export interface AdminCredentials {
  username: string;
  passwordHash: string;
  mustChangePassword?: boolean;
  updatedAt?: number;
}

const runtimeDir = path.join(dataDir, 'runtime');
const adminAuthFile = path.join(runtimeDir, 'admin_auth.json');
const DEFAULT_ADMIN_PASSWORD = 'noavaran2026';

function hashPassword(password: string, saltHex?: string): string {
  const salt = saltHex ? Buffer.from(saltHex, 'hex') : crypto.randomBytes(16);
  const derived = crypto.scryptSync(password, salt, 32);
  return `scrypt$${salt.toString('hex')}$${derived.toString('hex')}`;
}

function verifyPassword(password: string, stored: string): boolean {
  const [scheme, saltHex, hashHex] = stored.split('$');
  if (scheme !== 'scrypt' || !saltHex || !hashHex) return false;
  const expected = Buffer.from(hashHex, 'hex');
  const actual = Buffer.from(hashPassword(password, saltHex).split('$')[2], 'hex');
  return expected.length === actual.length && crypto.timingSafeEqual(expected, actual);
}

function safeEqualStrings(a: string, b: string): boolean {
  const ab = Buffer.from(a);
  const bb = Buffer.from(b);
  return ab.length === bb.length && crypto.timingSafeEqual(ab, bb);
}

function readStoredCredentials(): AdminCredentials | null {
  try {
    if (fs.existsSync(adminAuthFile)) {
      const parsed = JSON.parse(fs.readFileSync(adminAuthFile, 'utf-8')) as Partial<AdminCredentials>;
      if (parsed.username && parsed.passwordHash) {
        return {
          username: parsed.username,
          passwordHash: parsed.passwordHash,
          mustChangePassword: Boolean(parsed.mustChangePassword),
          updatedAt: typeof parsed.updatedAt === 'number' ? parsed.updatedAt : undefined,
        };
      }
    }
  } catch (error) {
    console.error('Error reading admin credentials:', error);
  }
  return null;
}

export async function getAdminCredentials(): Promise<AdminCredentials> {
  const stored = readStoredCredentials();
  if (stored) return stored;

  const envPassword = process.env.ADMIN_PASSWORD;
  const seedPassword = envPassword && envPassword.length >= 8 ? envPassword : DEFAULT_ADMIN_PASSWORD;

  // First run with no stored credentials: seed default credentials with mustChangePassword: true.
  const creds: AdminCredentials = {
    username: process.env.ADMIN_USERNAME || 'admin',
    passwordHash: hashPassword(seedPassword),
    mustChangePassword: true,
    updatedAt: Date.now(),
  };

  try {
    fs.mkdirSync(runtimeDir, { recursive: true });
    const tmp = `${adminAuthFile}.${process.pid}.tmp`;
    fs.writeFileSync(tmp, JSON.stringify(creds, null, 2), { encoding: 'utf-8', mode: 0o600 });
    fs.renameSync(tmp, adminAuthFile);
    return creds;
  } catch (error: any) {
    if (error?.code === 'EEXIST') return readStoredCredentials() || creds;
    console.error('[admin] Could not persist seed credentials:', error);
    return creds;
  }
}

export async function verifyAdminLogin(username: string, password: string): Promise<boolean> {
  const creds = await getAdminCredentials();
  const userOk = safeEqualStrings(String(username || ''), creds.username);
  const passOk = verifyPassword(String(password || ''), creds.passwordHash);
  return userOk && passOk;
}

export async function updateAdminCredentials(updates: { username?: string; password?: string }): Promise<{ username: string }> {
  const current = await getAdminCredentials();
  const updated: AdminCredentials = {
    username: updates.username?.trim() || current.username,
    passwordHash: updates.password?.trim() ? hashPassword(updates.password.trim()) : current.passwordHash,
    mustChangePassword: false,
    updatedAt: Date.now(),
  };
  fs.mkdirSync(runtimeDir, { recursive: true });
  const tmp = `${adminAuthFile}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, JSON.stringify(updated, null, 2), { encoding: 'utf-8', mode: 0o600 });
  fs.renameSync(tmp, adminAuthFile);
  return { username: updated.username };
}

// CONSULTATION REQUESTS
export interface ConsultationItem {
  id: string;
  name: string;
  phone: string;
  projectType: string;
  message?: string;
  status: 'new' | 'contacted' | 'archived';
  createdAt: string;
}


export async function getConsultations(): Promise<ConsultationItem[]> {
  const data = readJsonFile<ConsultationItem[]>('consultations.json', []);
  return data;
}

export async function createConsultation(item: Omit<ConsultationItem, 'id' | 'createdAt' | 'status'>): Promise<ConsultationItem> {
  const list = await getConsultations();
  const newItem: ConsultationItem = {
    ...item,
    id: `lead-${Date.now()}`,
    status: 'new',
    createdAt: new Intl.DateTimeFormat('fa-IR', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
    }).format(new Date()),
  };
  const updated = [newItem, ...list];
  writeJsonFile('consultations.json', updated);
  return newItem;
}

export async function updateConsultation(id: string, updates: Partial<ConsultationItem>): Promise<ConsultationItem | null> {
  const list = await getConsultations();
  const index = list.findIndex(c => c.id === id);
  if (index === -1) return null;
  const updatedItem = { ...list[index], ...updates };
  list[index] = updatedItem;
  writeJsonFile('consultations.json', list);
  return updatedItem;
}

export async function deleteConsultation(id: string): Promise<boolean> {
  const list = await getConsultations();
  const filtered = list.filter(c => c.id !== id);
  if (filtered.length === list.length) return false;
  writeJsonFile('consultations.json', filtered);
  return true;
}

// CATEGORIES (Projects & Articles)
const defaultCategories: CategoriesData = {
  projects: [
    { id: 'banking-gov', nameFa: 'بانکی و دولتی', nameEn: 'Banking & Government', nameAr: 'المصارف والقطاع الحكومي' },
    { id: 'commercial-corp', nameFa: 'تجاری و اداری', nameEn: 'Commercial & Corporate', nameAr: 'تجاري وإداري' },
    { id: 'residential-villa', nameFa: 'مسکونی و ویلایی', nameEn: 'Residential & Luxury Villas', nameAr: 'سكني وفلل فاخرة' },
    { id: 'towers-coop', nameFa: 'تعاونی و برج‌ها', nameEn: 'Towers & Housing Cooperatives', nameAr: 'أبراج وجمعيات إسكانية' },
  ],
  articles: [
    { id: 'knowledge-buying', nameFa: 'دانشنامه و راهنمای خرید', nameEn: 'Knowledge & Buying Guide', nameAr: 'معرفة ودليل الشراء' },
    { id: 'technical-safety', nameFa: 'فنی و استانداردهای ایمنی', nameEn: 'Technical & Safety Standards', nameAr: 'معايير السلامة والمواصفات الفنية' },
    { id: 'architecture-innovation', nameFa: 'معماری و نوآوری', nameEn: 'Architecture & Innovation', nameAr: 'العمارة والابتكار' },
    { id: 'technical-comparison', nameFa: 'مقایسه فنی سیستم‌ها', nameEn: 'Technical Comparison', nameAr: 'المقارنة الفنية للأنظمة' },
  ],
};

export async function getCategories(): Promise<CategoriesData> {
  const data = readJsonFile<CategoriesData>('categories.json', defaultCategories);
  if (!data || !data.projects || !data.articles) {
    return defaultCategories;
  }
  return data;
}

export async function updateCategories(data: CategoriesData): Promise<CategoriesData> {
  writeJsonFile('categories.json', data);
  return data;
}

export async function saveCategory(
  type: 'projects' | 'articles',
  category: CategoryItem,
  oldNameFa?: string
): Promise<CategoryItem> {
  const current = await getCategories();
  const list = [...(current[type] || [])];
  const existingIdx = list.findIndex((c) => c.id === category.id);

  if (existingIdx >= 0) {
    const prev = list[existingIdx];
    list[existingIdx] = { ...prev, ...category };
    const oldFa = oldNameFa || prev.nameFa;
    if (oldFa && category.nameFa && oldFa !== category.nameFa) {
      if (type === 'projects') {
        const projs = await getProjects();
        let changed = false;
        projs.forEach((p) => {
          if (p.category === oldFa || p.category === prev.id) {
            p.category = category.nameFa;
            changed = true;
          }
        });
        if (changed) writeJsonFile('projects.json', projs);
      } else {
        const arts = await getArticles();
        let changed = false;
        arts.forEach((a) => {
          if (a.category === oldFa || a.category === prev.id) {
            a.category = category.nameFa;
            changed = true;
          }
        });
        if (changed) writeJsonFile('articles.json', arts);
      }
    }
  } else {
    list.push(category);
  }

  current[type] = list;
  writeJsonFile('categories.json', current);
  return category;
}

export async function deleteCategory(
  type: 'projects' | 'articles',
  idOrName: string,
  reassignToName?: string
): Promise<{ success: boolean; error?: string }> {
  const current = await getCategories();
  const list = current[type] || [];
  const target = list.find((c) => c.id === idOrName || c.nameFa === idOrName);
  if (!target) return { success: false, error: 'دسته‌بندی مورد نظر یافت نشد.' };

  if (type === 'projects') {
    const projs = await getProjects();
    const using = projs.filter((p) => p.category === target.nameFa || p.category === target.id);
    if (using.length > 0) {
      if (!reassignToName) {
        return {
          success: false,
          error: `این دسته‌بندی در ${using.length} پروژه استفاده شده است. لطفاً ابتدا دسته‌بندی جایگزین مشخص نمایید.`,
        };
      }
      const reassignTarget = list.find(
        (c) => (c.id === reassignToName || c.nameFa === reassignToName) && c.id !== target.id
      );
      if (!reassignTarget) {
        return {
          success: false,
          error: 'دسته‌بندی جایگزین مشخص‌شده نامعتبر است.',
        };
      }
      projs.forEach((p) => {
        if (p.category === target.nameFa || p.category === target.id) {
          p.category = reassignTarget.nameFa;
        }
      });
      writeJsonFile('projects.json', projs);
    }
  } else {
    const arts = await getArticles();
    const using = arts.filter((a) => a.category === target.nameFa || a.category === target.id);
    if (using.length > 0) {
      if (!reassignToName) {
        return {
          success: false,
          error: `این دسته‌بندی در ${using.length} مقاله استفاده شده است. لطفاً ابتدا دسته‌بندی جایگزین مشخص نمایید.`,
        };
      }
      const reassignTarget = list.find(
        (c) => (c.id === reassignToName || c.nameFa === reassignToName) && c.id !== target.id
      );
      if (!reassignTarget) {
        return {
          success: false,
          error: 'دسته‌بندی جایگزین مشخص‌شده نامعتبر است.',
        };
      }
      arts.forEach((a) => {
        if (a.category === target.nameFa || a.category === target.id) {
          a.category = reassignTarget.nameFa;
        }
      });
      writeJsonFile('articles.json', arts);
    }
  }

  current[type] = list.filter((c) => c.id !== target.id);
  writeJsonFile('categories.json', current);
  return { success: true };
}
