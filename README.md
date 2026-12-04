# مكتبة py_consul للغة APL

مكتبة consul للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `consul`.

## التثبيت

```
عمار مكتبة تحميل py_consul
```

أو من داخل مشروعك:

```apl
استورد consul
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `consul`، فلازم تكون متسطبة:

```
pip install py-consul
```

## الكلمات اللي بتضيفها

**207 عنصراً عربياً** (الدوال: 203، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونسول_أساس_HTTP_كلينت` | `consul.base.HTTPClient` | دالة |
| `كونسول_أساس_HTTP_كلينت_أغلق` | `consul.base.HTTPClient.close` | دالة |
| `كونسول_أساس_HTTP_كلينت_احذف` | `consul.base.HTTPClient.delete` | دالة |
| `كونسول_أساس_HTTP_كلينت_بوت` | `consul.base.HTTPClient.put` | دالة |
| `كونسول_أساس_HTTP_كلينت_بوست` | `consul.base.HTTPClient.post` | دالة |
| `كونسول_أساس_HTTP_كلينت_جلب` | `consul.base.HTTPClient.get` | دالة |
| `كونسول_أساس_HTTP_كلينت_وري` | `consul.base.HTTPClient.uri` | دالة |
| `كونسول_أساس_ريسبونس` | `consul.base.Response` | دالة |
| `كونسول_أساس_كونسول` | `consul.base.Consul` | دالة |
| `كونسول_أساس_كونسول_بريبار_هيديرس` | `consul.base.Consul.prepare_headers` | دالة |
| `كونسول_أساس_كونسول_هتب_كونيكت` | `consul.base.Consul.http_connect` | دالة |
| `كونسول_ابي_إعداد_إعداد` | `consul.api.config.Config` | دالة |
| `كونسول_ابي_إعداد_إعداد_احذف` | `consul.api.config.Config.delete` | دالة |
| `كونسول_ابي_إعداد_إعداد_جلب` | `consul.api.config.Config.get` | دالة |
| `كونسول_ابي_إعداد_إعداد_ضبط` | `consul.api.config.Config.set` | دالة |
| `كونسول_ابي_إعداد_إعداد_قائمة` | `consul.api.config.Config.list` | دالة |
| `كونسول_ابي_إعداد_إعداد_ينتري` | `consul.api.config.ConfigEntry` | دالة |
| `كونسول_ابي_اجينت_اجينت` | `consul.api.agent.Agent` | دالة |
| `كونسول_ابي_اجينت_اجينت_اربط` | `consul.api.agent.Agent.join` | دالة |
| `كونسول_ابي_اجينت_اجينت_تشيكس` | `consul.api.agent.Agent.checks` | دالة |
| `كونسول_ابي_اجينت_اجينت_ريلود` | `consul.api.agent.Agent.reload` | دالة |
| `كونسول_ابي_اجينت_اجينت_سيرفيسيس` | `consul.api.agent.Agent.services` | دالة |
| `كونسول_ابي_اجينت_اجينت_سيرفيك_ديفينيتيون` | `consul.api.agent.Agent.service_definition` | دالة |
| `كونسول_ابي_اجينت_اجينت_سيلف` | `consul.api.agent.Agent.self` | دالة |
| `كونسول_ابي_اجينت_اجينت_فورك_ليف` | `consul.api.agent.Agent.force_leave` | دالة |
| `كونسول_ابي_اجينت_اجينت_ليف` | `consul.api.agent.Agent.leave` | دالة |
| `كونسول_ابي_اجينت_اجينت_مونيتور` | `consul.api.agent.Agent.monitor` | دالة |
| `كونسول_ابي_اجينت_اجينت_ميتريكس` | `consul.api.agent.Agent.metrics` | دالة |
| `كونسول_ابي_اجينت_اجينت_ميمبيرس` | `consul.api.agent.Agent.members` | دالة |
| `كونسول_ابي_اجينت_اجينت_مينتينانك` | `consul.api.agent.Agent.maintenance` | دالة |
| `كونسول_ابي_اكل_ACL` | `consul.api.acl.ACL` | دالة |
| `كونسول_ابي_اكل_ACL_بوتستراب` | `consul.api.acl.ACL.bootstrap` | دالة |
| `كونسول_ابي_اكل_ACL_لوجاوت` | `consul.api.acl.ACL.logout` | دالة |
| `كونسول_ابي_اكل_ACL_لوجين` | `consul.api.acl.ACL.login` | دالة |
| `كونسول_ابي_اكل_اكل_لوجين_نتيجة` | `consul.api.acl.AclLoginResult` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اكل_اوث_ميثود` | `consul.api.acl.auth_method.AclAuthMethod` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود` | `consul.api.acl.auth_method.AuthMethod` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_إنشاء` | `consul.api.acl.auth_method.AuthMethod.create` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_احذف` | `consul.api.acl.auth_method.AuthMethod.delete` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_اقرأ` | `consul.api.acl.auth_method.AuthMethod.read` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_حدّث` | `consul.api.acl.auth_method.AuthMethod.update` | دالة |
| `كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_قائمة` | `consul.api.acl.auth_method.AuthMethod.list` | دالة |
| `كونسول_ابي_اكل_بوليسي_بوليسي` | `consul.api.acl.policy.Policy` | دالة |
| `كونسول_ابي_اكل_بوليسي_بوليسي_إنشاء` | `consul.api.acl.policy.Policy.create` | دالة |
| `كونسول_ابي_اكل_بوليسي_بوليسي_احذف` | `consul.api.acl.policy.Policy.delete` | دالة |
| `كونسول_ابي_اكل_بوليسي_بوليسي_اقرأ` | `consul.api.acl.policy.Policy.read` | دالة |
| `كونسول_ابي_اكل_بوليسي_بوليسي_حدّث` | `consul.api.acl.policy.Policy.update` | دالة |
| `كونسول_ابي_اكل_بوليسي_بوليسي_قائمة` | `consul.api.acl.policy.Policy.list` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_اكل_بيندينج_رول` | `consul.api.acl.binding_rule.AclBindingRule` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول` | `consul.api.acl.binding_rule.BindingRule` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_إنشاء` | `consul.api.acl.binding_rule.BindingRule.create` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_احذف` | `consul.api.acl.binding_rule.BindingRule.delete` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_اقرأ` | `consul.api.acl.binding_rule.BindingRule.read` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_حدّث` | `consul.api.acl.binding_rule.BindingRule.update` | دالة |
| `كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_قائمة` | `consul.api.acl.binding_rule.BindingRule.list` | دالة |
| `كونسول_ابي_اكل_توكين_اكل_بوليسي_لينك` | `consul.api.acl.token.AclPolicyLink` | دالة |
| `كونسول_ابي_اكل_توكين_اكل_توكين` | `consul.api.acl.token.AclToken` | دالة |
| `كونسول_ابي_اكل_توكين_بارس_يدينتيتيس` | `consul.api.acl.token.parse_identities` | دالة |
| `كونسول_ابي_اكل_توكين_توكين` | `consul.api.acl.token.Token` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_إنشاء` | `consul.api.acl.token.Token.create` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_احذف` | `consul.api.acl.token.Token.delete` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_اقرأ` | `consul.api.acl.token.Token.read` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_اقرأ_سيلف` | `consul.api.acl.token.Token.read_self` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_حدّث` | `consul.api.acl.token.Token.update` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_قائمة` | `consul.api.acl.token.Token.list` | دالة |
| `كونسول_ابي_اكل_توكين_توكين_كلون` | `consul.api.acl.token.Token.clone` | دالة |
| `كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي` | `consul.api.acl.templated_policy.TemplatedPolicy` | دالة |
| `كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي_اقرأ` | `consul.api.acl.templated_policy.TemplatedPolicy.read` | دالة |
| `كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي_بريفيو` | `consul.api.acl.templated_policy.TemplatedPolicy.preview` | دالة |
| `كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي_قائمة` | `consul.api.acl.templated_policy.TemplatedPolicy.list` | دالة |
| `كونسول_ابي_اكل_رول_اكل_بوليسي_لينك` | `consul.api.acl.role.AclPolicyLink` | دالة |
| `كونسول_ابي_اكل_رول_اكل_تيمبلاتيد_بوليسي` | `consul.api.acl.role.AclTemplatedPolicy` | دالة |
| `كونسول_ابي_اكل_رول_اكل_رول` | `consul.api.acl.role.AclRole` | دالة |
| `كونسول_ابي_اكل_رول_اكل_سيرفيك_يدينتيتي` | `consul.api.acl.role.AclServiceIdentity` | دالة |
| `كونسول_ابي_اكل_رول_اكل_نود_يدينتيتي` | `consul.api.acl.role.AclNodeIdentity` | دالة |
| `كونسول_ابي_اكل_رول_رول` | `consul.api.acl.role.Role` | دالة |
| `كونسول_ابي_اكل_رول_رول_إنشاء` | `consul.api.acl.role.Role.create` | دالة |
| `كونسول_ابي_اكل_رول_رول_احذف` | `consul.api.acl.role.Role.delete` | دالة |
| `كونسول_ابي_اكل_رول_رول_اقرأ` | `consul.api.acl.role.Role.read` | دالة |
| `كونسول_ابي_اكل_رول_رول_اقرأ_حسب_اسم` | `consul.api.acl.role.Role.read_by_name` | دالة |
| `كونسول_ابي_اكل_رول_رول_حدّث` | `consul.api.acl.role.Role.update` | دالة |
| `كونسول_ابي_اكل_رول_رول_قائمة` | `consul.api.acl.role.Role.list` | دالة |
| `كونسول_ابي_تكسن_تكسن` | `consul.api.txn.Txn` | دالة |
| `كونسول_ابي_تكسن_تكسن_بوت` | `consul.api.txn.Txn.put` | دالة |
| `كونسول_ابي_ديسكوفيري_سلسلة_ديسكوفيري_سلسلة` | `consul.api.discovery_chain.DiscoveryChain` | دالة |
| `كونسول_ابي_ديسكوفيري_سلسلة_ديسكوفيري_سلسلة_جلب` | `consul.api.discovery_chain.DiscoveryChain.get` | دالة |
| `كونسول_ابي_ديسكوفيري_سلسلة_ديسكوفيري_سلسلة_ريسبونس` | `consul.api.discovery_chain.DiscoveryChainResponse` | دالة |
| `كونسول_ابي_ستاتوس_ستاتوس` | `consul.api.status.Status` | دالة |
| `كونسول_ابي_ستاتوس_ستاتوس_بيرس` | `consul.api.status.Status.peers` | دالة |
| `كونسول_ابي_ستاتوس_ستاتوس_ليدير` | `consul.api.status.Status.leader` | دالة |
| `كونسول_ابي_سنابشوت_سنابشوت` | `consul.api.snapshot.Snapshot` | دالة |
| `كونسول_ابي_سنابشوت_سنابشوت_ريستور` | `consul.api.snapshot.Snapshot.restore` | دالة |
| `كونسول_ابي_سنابشوت_سنابشوت_ساف` | `consul.api.snapshot.Snapshot.save` | دالة |
| `كونسول_ابي_سيسيون_سيسيون` | `consul.api.session.Session` | دالة |
| `كونسول_ابي_سيسيون_سيسيون_إنشاء` | `consul.api.session.Session.create` | دالة |
| `كونسول_ابي_سيسيون_سيسيون_ديستروي` | `consul.api.session.Session.destroy` | دالة |
| `كونسول_ابي_سيسيون_سيسيون_رينيو` | `consul.api.session.Session.renew` | دالة |
| `كونسول_ابي_سيسيون_سيسيون_قائمة` | `consul.api.session.Session.list` | دالة |
| `كونسول_ابي_سيسيون_سيسيون_معلومات` | `consul.api.session.Session.info` | دالة |
| `كونسول_ابي_سيسيون_سيسيون_نود` | `consul.api.session.Session.node` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج` | `consul.api.catalog.Catalog` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_جاتيوي_سيرفيسيس` | `consul.api.catalog.Catalog.gateway_services` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_داتاسينتيرس` | `consul.api.catalog.Catalog.datacenters` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_ديريجيستير` | `consul.api.catalog.Catalog.deregister` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_ريجيستير` | `consul.api.catalog.Catalog.register` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_سيرفيسيس` | `consul.api.catalog.Catalog.services` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_سيرفيك` | `consul.api.catalog.Catalog.service` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_كونيكت` | `consul.api.catalog.Catalog.connect` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_نود` | `consul.api.catalog.Catalog.node` | دالة |
| `كونسول_ابي_كاتالوج_كاتالوج_نوديس` | `consul.api.catalog.Catalog.nodes` | دالة |
| `كونسول_ابي_كف_KV` | `consul.api.kv.KV` | دالة |
| `كونسول_ابي_كف_KV_احذف` | `consul.api.kv.KV.delete` | دالة |
| `كونسول_ابي_كف_KV_بوت` | `consul.api.kv.KV.put` | دالة |
| `كونسول_ابي_كف_KV_جلب` | `consul.api.kv.KV.get` | دالة |
| `كونسول_ابي_كورديناتيس_كوردينات` | `consul.api.coordinates.Coordinate` | دالة |
| `كونسول_ابي_كورديناتيس_كوردينات_حدّث` | `consul.api.coordinates.Coordinate.update` | دالة |
| `كونسول_ابي_كورديناتيس_كوردينات_داتاسينتيرس` | `consul.api.coordinates.Coordinate.datacenters` | دالة |
| `كونسول_ابي_كورديناتيس_كوردينات_نود` | `consul.api.coordinates.Coordinate.node` | دالة |
| `كونسول_ابي_كورديناتيس_كوردينات_نوديس` | `consul.api.coordinates.Coordinate.nodes` | دالة |
| `كونسول_ابي_كونيكت_كونيكت` | `consul.api.connect.Connect` | دالة |
| `كونسول_ابي_كونيكت_ينتينتيون` | `consul.api.connect.Intention` | دالة |
| `كونسول_ابي_كويري_كويري` | `consul.api.query.Query` | دالة |
| `كونسول_ابي_كويري_كويري_إنشاء` | `consul.api.query.Query.create` | دالة |
| `كونسول_ابي_كويري_كويري_احذف` | `consul.api.query.Query.delete` | دالة |
| `كونسول_ابي_كويري_كويري_جلب` | `consul.api.query.Query.get` | دالة |
| `كونسول_ابي_كويري_كويري_حدّث` | `consul.api.query.Query.update` | دالة |
| `كونسول_ابي_كويري_كويري_قائمة` | `consul.api.query.Query.list` | دالة |
| `كونسول_ابي_كويري_كويري_يكسبلين` | `consul.api.query.Query.explain` | دالة |
| `كونسول_ابي_كويري_كويري_يكسيكوت` | `consul.api.query.Query.execute` | دالة |
| `كونسول_ابي_هيلث_هيلث` | `consul.api.health.Health` | دالة |
| `كونسول_ابي_هيلث_هيلث_تشيكس` | `consul.api.health.Health.checks` | دالة |
| `كونسول_ابي_هيلث_هيلث_حالة` | `consul.api.health.Health.state` | دالة |
| `كونسول_ابي_هيلث_هيلث_سيرفيك` | `consul.api.health.Health.service` | دالة |
| `كونسول_ابي_هيلث_هيلث_كونيكت` | `consul.api.health.Health.connect` | دالة |
| `كونسول_ابي_هيلث_هيلث_نود` | `consul.api.health.Health.node` | دالة |
| `كونسول_ابي_هيلث_هيلث_ينجريس` | `consul.api.health.Health.ingress` | دالة |
| `كونسول_ابي_وبيراتور_اوتوبيلوت_سيرفير_هيلث` | `consul.api.operator.AutopilotServerHealth` | دالة |
| `كونسول_ابي_وبيراتور_اوتوبيلوت_كونفيجوراتيون` | `consul.api.operator.AutopilotConfiguration` | دالة |
| `كونسول_ابي_وبيراتور_اوتوبيلوت_هيلث` | `consul.api.operator.AutopilotHealth` | دالة |
| `كونسول_ابي_وبيراتور_كيرينج_ريسبونس` | `consul.api.operator.KeyringResponse` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور` | `consul.api.operator.Operator` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_اوتوبيلوت_كونفيجوراتيون` | `consul.api.operator.Operator.autopilot_configuration` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_اوتوبيلوت_هيلث` | `consul.api.operator.Operator.autopilot_health` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_حدّث_اوتوبيلوت_كونفيجوراتيون` | `consul.api.operator.Operator.update_autopilot_configuration` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_رافت_إعداد` | `consul.api.operator.Operator.raft_config` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_رافت_احذف_بير` | `consul.api.operator.Operator.raft_remove_peer` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_رافت_ترانسفير_ليدير` | `consul.api.operator.Operator.raft_transfer_leader` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_كيرينج_احذف` | `consul.api.operator.Operator.keyring_remove` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_كيرينج_قائمة` | `consul.api.operator.Operator.keyring_list` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_كيرينج_وس` | `consul.api.operator.Operator.keyring_use` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_كيرينج_ينستال` | `consul.api.operator.Operator.keyring_install` | دالة |
| `كونسول_ابي_وبيراتور_وبيراتور_وساج` | `consul.api.operator.Operator.usage` | دالة |
| `كونسول_ابي_وبيراتور_وساج_داتاسينتير` | `consul.api.operator.UsageDatacenter` | دالة |
| `كونسول_ابي_وبيراتور_وساج_ريسبونس` | `consul.api.operator.UsageResponse` | دالة |
| `كونسول_ابي_يفينت_يفينت` | `consul.api.event.Event` | دالة |
| `كونسول_ابي_يفينت_يفينت_فير` | `consul.api.event.Event.fire` | دالة |
| `كونسول_ابي_يفينت_يفينت_قائمة` | `consul.api.event.Event.list` | دالة |
| `كونسول_تشيك_تشيك` | `consul.check.Check` | دالة |
| `كونسول_تشيك_تشيك_تكب` | `consul.check.Check.tcp` | دالة |
| `كونسول_تشيك_تشيك_جربك` | `consul.check.Check.grpc` | دالة |
| `كونسول_تشيك_تشيك_دوكير` | `consul.check.Check.docker` | دالة |
| `كونسول_تشيك_تشيك_سكريبت` | `consul.check.Check.script` | دالة |
| `كونسول_تشيك_تشيك_مدة_حياة` | `consul.check.Check.ttl` | دالة |
| `كونسول_تشيك_تشيك_هتب` | `consul.check.Check.http` | دالة |
| `كونسول_تورنادو_HTTP_كلينت` | `consul.tornado.HTTPClient` | دالة |
| `كونسول_تورنادو_HTTP_كلينت_احذف` | `consul.tornado.HTTPClient.delete` | دالة |
| `كونسول_تورنادو_HTTP_كلينت_بوت` | `consul.tornado.HTTPClient.put` | دالة |
| `كونسول_تورنادو_HTTP_كلينت_بوست` | `consul.tornado.HTTPClient.post` | دالة |
| `كونسول_تورنادو_HTTP_كلينت_جلب` | `consul.tornado.HTTPClient.get` | دالة |
| `كونسول_تورنادو_HTTP_كلينت_ريسبونس` | `consul.tornado.HTTPClient.response` | دالة |
| `كونسول_تورنادو_كونسول` | `consul.tornado.Consul` | دالة |
| `كونسول_تورنادو_كونسول_كونيكت` | `consul.tornado.Consul.connect` | دالة |
| `كونسول_رد_نداء_CB` | `consul.callback.CB` | دالة |
| `كونسول_رد_نداء_CB_بولين` | `consul.callback.CB.boolean` | دالة |
| `كونسول_رد_نداء_CB_بيناري` | `consul.callback.CB.binary` | دالة |
| `كونسول_رد_نداء_CB_جسون` | `consul.callback.CB.json` | دالة |
| `كونسول_ستد_HTTP_كلينت` | `consul.std.HTTPClient` | دالة |
| `كونسول_ستد_HTTP_كلينت_أغلق` | `consul.std.HTTPClient.close` | دالة |
| `كونسول_ستد_HTTP_كلينت_احذف` | `consul.std.HTTPClient.delete` | دالة |
| `كونسول_ستد_HTTP_كلينت_بوت` | `consul.std.HTTPClient.put` | دالة |
| `كونسول_ستد_HTTP_كلينت_بوست` | `consul.std.HTTPClient.post` | دالة |
| `كونسول_ستد_HTTP_كلينت_جلب` | `consul.std.HTTPClient.get` | دالة |
| `كونسول_ستد_HTTP_كلينت_ريسبونس` | `consul.std.HTTPClient.response` | دالة |
| `كونسول_ستد_HTTP_كلينت_مهلة` | `consul.std.HTTPClient.timeout` | دالة |
| `كونسول_ستد_بارس_دوراتيون` | `consul.std.parse_duration` | دالة |
| `كونسول_ستد_كونسول` | `consul.std.Consul` | دالة |
| `كونسول_ستد_كونسول_هتب_كونيكت` | `consul.std.Consul.http_connect` | دالة |
| `كونسول_يكسيبتيونس_ACL_بيرميسيون_دينيد` | `consul.exceptions.ACLPermissionDenied` | دالة |
| `كونسول_يكسيبتيونس_ACL_ديسابليد` | `consul.exceptions.ACLDisabled` | دالة |
| `كونسول_يكسيبتيونس_باد_ريكويست` | `consul.exceptions.BadRequest` | دالة |
| `كونسول_يكسيبتيونس_كلينت_خطأ` | `consul.exceptions.ClientError` | دالة |
| `كونسول_يكسيبتيونس_كونسول_استثناء` | `consul.exceptions.ConsulException` | دالة |
| `كونسول_يكسيبتيونس_مهلة` | `consul.exceptions.Timeout` | دالة |
| `كونسول_يكسيبتيونس_نوت_فاوند` | `consul.exceptions.NotFound` | دالة |
| `كونسول_يو_HTTP_كلينت` | `consul.aio.HTTPClient` | دالة |
| `كونسول_يو_HTTP_كلينت_أغلق` | `consul.aio.HTTPClient.close` | دالة |
| `كونسول_يو_HTTP_كلينت_احذف` | `consul.aio.HTTPClient.delete` | دالة |
| `كونسول_يو_HTTP_كلينت_بوت` | `consul.aio.HTTPClient.put` | دالة |
| `كونسول_يو_HTTP_كلينت_بوست` | `consul.aio.HTTPClient.post` | دالة |
| `كونسول_يو_HTTP_كلينت_جلب` | `consul.aio.HTTPClient.get` | دالة |
| `كونسول_يو_كونسول` | `consul.aio.Consul` | دالة |
| `كونسول_يو_كونسول_أغلق` | `consul.aio.Consul.close` | دالة |
| `كونسول_يو_كونسول_هتب_كونيكت` | `consul.aio.Consul.http_connect` | دالة |
| `كونسول_أساس_TYPE_تشيكينج` | `consul.base.TYPE_CHECKING` | ثابت |
| `كونسول_رد_نداء_TYPE_تشيكينج` | `consul.callback.TYPE_CHECKING` | ثابت |
| `كونسول_ستد_افتراضي_WAIT` | `consul.std.DEFAULT_WAIT` | ثابت |
| `كونسول_ستد_افتراضي_مهلة` | `consul.std.DEFAULT_TIMEOUT` | ثابت |
